##### ​C6.2.463
SUB (shifted register)

##### C6.2.463 SUB (shifted register)

Subtract optionally-shifted register

This instruction subtracts an optionally-shifted register value from a register value, and writes the result to the destination register.

This instruction is used by the alias <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-297-NEG--shifted-register-?lang=en#isa_neg_sub_addsub_shift" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-297-NEG--shifted-register-?lang=en#isa_neg_sub_addsub_shift">NEG (shifted register)</a>.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed8988a?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed8988a" />

</div>

###### Encoding for the 32-bit variant

Applies when `(sf == '0')`

<div>

    SUB  <Wd>, <Wn>, <Wm>{, <shift> #<amount>}

</div>

###### Encoding for the 64-bit variant

Applies when `(sf == '1')`

<div>

    SUB  <Xd>, <Xn>, <Xm>{, <shift> #<amount>}

</div>

###### Decode for all variants of this encoding

<div>

    if shift == ‘11’ then EndOfDecode(Decode_UNDEF); end;
    if sf == ‘0’ && imm6[5] == ‘1’ then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rm);
    let datasize : integer{} = 32 << UInt(sf);
    let shift_type : ShiftType = DecodeShift(shift);
    let shift_amount : integer = UInt(imm6);

</div>

###### Assembler Symbols

\<Wd\>  
<a href="" id="isa_sub_addsub_shift_wdorwzr">​</a>

Is the 32-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Wn\>  
<a href="" id="isa_sub_addsub_shift_wnorwzr__3">​</a>

Is the 32-bit name of the first general-purpose source register, encoded in the “Rn” field.

<!-- -->

\<Wm\>  
<a href="" id="isa_sub_addsub_shift_wmorwzr__2">​</a>

Is the 32-bit name of the second general-purpose source register, encoded in the “Rm” field.

<!-- -->

\<shift\>  
<a href="" id="isa_sub_addsub_shift_shift_option__2">​</a>

Is the optional shift type to be applied to the second source operand, defaulting to LSL and encoded in “shift”:

| **shift** | **\<shift\>** |
|-----------|---------------|
| `00`      | `LSL`         |
| `01`      | `LSR`         |
| `10`      | `ASR`         |
| `11`      | `RESERVED`    |

<!-- -->

\<amount\>  
<a href="" id="isa_sub_addsub_shift_amount__5">​</a>

For the “32-bit” variant: is the shift amount, in the range 0 to 31, defaulting to 0 and encoded in the “imm6” field.

<a href="" id="isa_sub_addsub_shift_amount__6">​</a>

For the “64-bit” variant: is the shift amount, in the range 0 to 63, defaulting to 0 and encoded in the “imm6” field.

<!-- -->

\<Xd\>  
<a href="" id="isa_sub_addsub_shift_xdorxzr__6">​</a>

Is the 64-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Xn\>  
<a href="" id="isa_sub_addsub_shift_xnorxzr__12">​</a>

Is the 64-bit name of the first general-purpose source register, encoded in the “Rn” field.

<!-- -->

\<Xm\>  
<a href="" id="isa_sub_addsub_shift_xmorxzr__4">​</a>

Is the 64-bit name of the second general-purpose source register, encoded in the “Rm” field.

###### Alias Conditions

| **Alias**                | **Is preferred when** |
|--------------------------|-----------------------|
| `NEG (shifted register)` | `Rn == '11111'`       |

###### Operation

<div>

    let operand1 : bits(datasize) = X{datasize}(n);
    let operand2 : bits(datasize) = NOT ShiftReg{datasize}(m, shift_type, shift_amount);
    var result : bits(datasize);
    (result, -) = AddWithCarry{datasize}(operand1, operand2, ‘1’);
    X{datasize}(d) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
