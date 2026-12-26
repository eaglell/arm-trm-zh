##### ​C6.2.469
SUBS (immediate)

##### C6.2.469 SUBS (immediate)

Subtract immediate value, setting flags

This instruction subtracts an optionally-shifted immediate value from a register value, and writes the result to the destination register. It updates the condition flags based on the result.

This instruction is used by the alias <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-96-CMP--immediate-?lang=en#isa_cmp_subs_addsub_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-96-CMP--immediate-?lang=en#isa_cmp_subs_addsub_imm">CMP (immediate)</a>.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ab6a?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ab6a" />

</div>

###### Encoding for the 32-bit variant

Applies when `(sf == '0')`

<div>

    SUBS  <Wd>, <Wn|WSP>, #<imm>{, <shift>}

</div>

###### Encoding for the 64-bit variant

Applies when `(sf == '1')`

<div>

    SUBS  <Xd>, <Xn|SP>, #<imm>{, <shift>}

</div>

###### Decode for all variants of this encoding

<div>

    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let datasize : integer{} = 32 << UInt(sf);
    let imm : bits(24) = if sh == ‘0’ then Zeros{12}::imm12 else imm12::Zeros{12};

</div>

###### Assembler Symbols

\<Wd\>  
<a href="" id="isa_subs_addsub_imm_wdorwzr">​</a>

Is the 32-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Wn\|WSP\>  
<a href="" id="isa_subs_addsub_imm_wnwsp_option">​</a>

Is the 32-bit name of the source general-purpose register or stack pointer, encoded in the “Rn” field.

<!-- -->

\<imm\>  
<a href="" id="isa_subs_addsub_imm_imm__17">​</a>

Is an unsigned immediate, in the range 0 to 4095, encoded in the “imm12” field.

<!-- -->

\<shift\>  
<a href="" id="isa_subs_addsub_imm_shift_option">​</a>

Is the optional left shift to apply to the immediate, defaulting to LSL \#0 and encoded in “sh”:

| **sh** | **\<shift\>** |
|--------|---------------|
| `0`    | `LSL #0`      |
| `1`    | `LSL #12`     |

<!-- -->

\<Xd\>  
<a href="" id="isa_subs_addsub_imm_xdorxzr__6">​</a>

Is the 64-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_subs_addsub_imm_xnsp_option__3">​</a>

Is the 64-bit name of the source general-purpose register or stack pointer, encoded in the “Rn” field.

###### Alias Conditions

| **Alias**         | **Is preferred when** |
|-------------------|-----------------------|
| `CMP (immediate)` | `Rd == '11111'`       |

###### Operation

<div>

    let operand1 : bits(datasize) = if n == 31 then SP{datasize}() else X{datasize}(n);
    let operand2 : bits(datasize) = NOT ZeroExtend{datasize}(imm);
    var result : bits(datasize);
    var nzcv : bits(4);
    (result, nzcv) = AddWithCarry{datasize}(operand1, operand2, ‘1’);
    X{datasize}(d) = result;
    PSTATE.[N,Z,C,V] = nzcv;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
