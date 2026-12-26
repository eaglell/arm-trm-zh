##### ​C6.2.303 ORR
(immediate)

##### C6.2.303 ORR (immediate)

Bitwise OR (immediate)

This instruction performs a bitwise (inclusive) OR between a register value and an immediate value, and writes the result to the destination register.

This instruction is used by the alias <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-283-MOV--bitmask-immediate-?lang=en#isa_mov_orr_log_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-283-MOV--bitmask-immediate-?lang=en#isa_mov_orr_log_imm">MOV (bitmask immediate)</a>.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a5c0?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a5c0" />

</div>

###### Encoding for the 32-bit variant

Applies when `(sf == '0' && N == '0')`

<div>

    ORR  <Wd|WSP>, <Wn>, #<imm>

</div>

###### Encoding for the 64-bit variant

Applies when `(sf == '1')`

<div>

    ORR  <Xd|SP>, <Xn>, #<imm>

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

\<Wd\|WSP\>  
<a href="" id="isa_orr_log_imm_wdwsp_option">​</a>

Is the 32-bit name of the destination general-purpose register or stack pointer, encoded in the “Rd” field.

<!-- -->

\<Wn\>  
<a href="" id="isa_orr_log_imm_wnorwzr">​</a>

Is the 32-bit name of the general-purpose source register, encoded in the “Rn” field.

<!-- -->

\<imm\>  
<a href="" id="isa_orr_log_imm_imm__bitmask">​</a>

Is the bitmask immediate. For encoding information, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-5-Data-processing---immediate/-C3-5-3-Logical--immediate-?lang=en#chdbgeib" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-5-Data-processing---immediate/-C3-5-3-Logical--immediate-?lang=en#chdbgeib">Logical (immediate)</a>.

<!-- -->

\<Xd\|SP\>  
<a href="" id="isa_orr_log_imm_xdsp_option">​</a>

Is the 64-bit name of the destination general-purpose register or stack pointer, encoded in the “Rd” field.

<!-- -->

\<Xn\>  
<a href="" id="isa_orr_log_imm_xnorxzr__11">​</a>

Is the 64-bit name of the general-purpose source register, encoded in the “Rn” field.

###### Alias Conditions

| **Alias**                 | **Is preferred when**                                    |
|---------------------------|----------------------------------------------------------|
| `MOV (bitmask immediate)` | `Rn == '11111' && !MoveWidePreferred(sf, N, imms, immr)` |

###### Operation

<div>

    let operand1 : bits(datasize) = X{datasize}(n);
    let operand2 : bits(datasize) = imm;
    let result : bits(datasize) = operand1 OR operand2;
    if d == 31 then
        SP{64}() = ZeroExtend{64}(result);
    else
        X{datasize}(d) = result;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
