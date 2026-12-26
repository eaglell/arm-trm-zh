##### ​C6.2.42 BICS (shifted register)

##### C6.2.42 BICS (shifted register)

Bitwise bit clear (shifted register), setting flags

This instruction performs a bitwise AND between a register value and the complement of an optionally-shifted register value, and writes the result to the destination register. It updates the condition flags based on the result.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a3cb?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a3cb" />

</div>

###### Encoding for the 32-bit variant

Applies when `(sf == '0')`

<div>

    BICS  <Wd>, <Wn>, <Wm>{, <shift> #<amount>}

</div>

###### Encoding for the 64-bit variant

Applies when `(sf == '1')`

<div>

    BICS  <Xd>, <Xn>, <Xm>{, <shift> #<amount>}

</div>

###### Decode for all variants of this encoding

<div>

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
<a href="" id="isa_bics_wdorwzr">​</a>

Is the 32-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Wn\>  
<a href="" id="isa_bics_wnorwzr__3">​</a>

Is the 32-bit name of the first general-purpose source register, encoded in the “Rn” field.

<!-- -->

\<Wm\>  
<a href="" id="isa_bics_wmorwzr__2">​</a>

Is the 32-bit name of the second general-purpose source register, encoded in the “Rm” field.

<!-- -->

\<shift\>  
<a href="" id="isa_bics_shift_option__3">​</a>

Is the optional shift to be applied to the final source, defaulting to LSL and encoded in “shift”:

| **shift** | **\<shift\>** |
|-----------|---------------|
| `00`      | `LSL`         |
| `01`      | `LSR`         |
| `10`      | `ASR`         |
| `11`      | `ROR`         |

<!-- -->

\<amount\>  
<a href="" id="isa_bics_amount__5">​</a>

For the “32-bit” variant: is the shift amount, in the range 0 to 31, defaulting to 0 and encoded in the “imm6” field.

<a href="" id="isa_bics_amount__6">​</a>

For the “64-bit” variant: is the shift amount, in the range 0 to 63, defaulting to 0 and encoded in the “imm6” field.

<!-- -->

\<Xd\>  
<a href="" id="isa_bics_xdorxzr__6">​</a>

Is the 64-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Xn\>  
<a href="" id="isa_bics_xnorxzr__12">​</a>

Is the 64-bit name of the first general-purpose source register, encoded in the “Rn” field.

<!-- -->

\<Xm\>  
<a href="" id="isa_bics_xmorxzr__4">​</a>

Is the 64-bit name of the second general-purpose source register, encoded in the “Rm” field.

###### Operation

<div>

    let operand1 : bits(datasize) = X{datasize}(n);
    let operand2 : bits(datasize) = ShiftReg{datasize}(m, shift_type, shift_amount);
    let result : bits(datasize) = operand1 AND NOT operand2;
    X{datasize}(d) = result;
    PSTATE.[N,Z,C,V] = result[datasize-1]::IsZeroBit{datasize}(result)::‘00’;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
