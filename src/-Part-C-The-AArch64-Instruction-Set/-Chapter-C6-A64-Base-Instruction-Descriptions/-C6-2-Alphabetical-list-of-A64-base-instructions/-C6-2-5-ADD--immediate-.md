##### ​C6.2.5
ADD (immediate)

##### C6.2.5 ADD (immediate)

Add immediate value

This instruction adds a register value and an optionally-shifted immediate value, and writes the result to the destination register.

This instruction is used by the alias <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-280-MOV--to-from-SP-?lang=en#isa_mov_add_addsub_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-280-MOV--to-from-SP-?lang=en#isa_mov_add_addsub_imm">MOV (to/from SP)</a>.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a790?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a790" />

</div>

###### Encoding for the 32-bit variant

Applies when `(sf == '0')`

<div>

    ADD  <Wd|WSP>, <Wn|WSP>, #<imm>{, <shift>}

</div>

###### Encoding for the 64-bit variant

Applies when `(sf == '1')`

<div>

    ADD  <Xd|SP>, <Xn|SP>, #<imm>{, <shift>}

</div>

###### Decode for all variants of this encoding

<div>

    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let datasize : integer{} = 32 << UInt(sf);
    let imm : bits(24) = if sh == ‘0’ then Zeros{12}::imm12 else imm12::Zeros{12};

</div>

###### Assembler Symbols

\<Wd\|WSP\>  
<a href="" id="isa_add_addsub_imm_wdwsp_option">​</a>

Is the 32-bit name of the destination general-purpose register or stack pointer, encoded in the “Rd” field.

<!-- -->

\<Wn\|WSP\>  
<a href="" id="isa_add_addsub_imm_wnwsp_option">​</a>

Is the 32-bit name of the source general-purpose register or stack pointer, encoded in the “Rn” field.

<!-- -->

\<imm\>  
<a href="" id="isa_add_addsub_imm_imm__17">​</a>

Is an unsigned immediate, in the range 0 to 4095, encoded in the “imm12” field.

<!-- -->

\<shift\>  
<a href="" id="isa_add_addsub_imm_shift_option">​</a>

Is the optional left shift to apply to the immediate, defaulting to LSL \#0 and encoded in “sh”:

| **sh** | **\<shift\>** |
|--------|---------------|
| `0`    | `LSL #0`      |
| `1`    | `LSL #12`     |

<!-- -->

\<Xd\|SP\>  
<a href="" id="isa_add_addsub_imm_xdsp_option">​</a>

Is the 64-bit name of the destination general-purpose register or stack pointer, encoded in the “Rd” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_add_addsub_imm_xnsp_option__3">​</a>

Is the 64-bit name of the source general-purpose register or stack pointer, encoded in the “Rn” field.

###### Alias Conditions

| **Alias**          | **Is preferred when**                                                      |
|--------------------|----------------------------------------------------------------------------|
| `MOV (to/from SP)` | `sh == '0' && imm12 == '000000000000' && (Rd == '11111' || Rn == '11111')` |

###### Operation

<div>

    let operand1 : bits(datasize) = if n == 31 then SP{datasize}() else X{datasize}(n);
    let operand2 : bits(datasize) = ZeroExtend{datasize}(imm);
    var result : bits(datasize);
    (result, -) = AddWithCarry{datasize}(operand1, operand2, ‘0’);
    if d == 31 then
        SP{64}() = ZeroExtend{64}(result);
    else
        X{datasize}(d) = result;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
