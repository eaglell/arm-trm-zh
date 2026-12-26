##### ​C6.2.466 SUBPS

##### C6.2.466 SUBPS

Subtract pointer, setting flags

This instruction subtracts the 56-bit address held in the second source register from the 56-bit address held in the first source register, sign-extends the result to 64 bits, and writes the result to the destination register. It updates the condition flags based on the result of the subtraction.

This instruction is used by the alias <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-98-CMPP?lang=en#isa_cmpp_subps" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-98-CMPP?lang=en#isa_cmpp_subps">CMPP</a>.

###### Integer

###### (FEAT_MTE)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b8c?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b8c" />

</div>

###### Encoding

<div>

    SUBPS  <Xd>, <Xn|SP>, <Xm|SP>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_MTE) then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rm);

</div>

###### Assembler Symbols

\<Xd\>  
<a href="" id="isa_subps_xdorxzr__6">​</a>

Is the 64-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_subps_xnsp_option__6">​</a>

Is the 64-bit name of the first source general-purpose register or stack pointer, encoded in the “Rn” field.

<!-- -->

\<Xm\|SP\>  
<a href="" id="isa_subps_xmsp_option__2">​</a>

Is the 64-bit name of the second general-purpose source register or stack pointer, encoded in the “Rm” field.

###### Alias Conditions

| **Alias** | **Is preferred when**       |
|-----------|-----------------------------|
| `CMPP`    | `S == '1' && Rd == '11111'` |

###### Operation

<div>

    var operand1 : bits(64) = if n == 31 then SP{64}() else X{64}(n);
    var operand2 : bits(64) = if m == 31 then SP{64}() else X{64}(m);
    operand1 = SignExtend{64}(operand1[55:0]);
    operand2 = NOT SignExtend{64}(operand2[55:0]);
    var result : bits(64);
    var nzcv : bits(4);
    (result, nzcv) = AddWithCarry{64}(operand1, operand2, ‘1’);
    X{64}(d) = result;
    PSTATE.[N,Z,C,V] = nzcv;

</div>
