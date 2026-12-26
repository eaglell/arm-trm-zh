##### ​C6.2.79 CCMN
(immediate)

##### C6.2.79 CCMN (immediate)

Conditional compare negative (immediate)

This instruction sets the value of the condition flags to the result of the comparison of a register value and a negated immediate value if the condition is TRUE, and an immediate value otherwise.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a1b7?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a1b7" />

</div>

###### Encoding for the 32-bit variant

Applies when `(sf == '0')`

<div>

    CCMN  <Wn>, #<imm>, #<nzcv>, <cond>

</div>

###### Encoding for the 64-bit variant

Applies when `(sf == '1')`

<div>

    CCMN  <Xn>, #<imm>, #<nzcv>, <cond>

</div>

###### Decode for all variants of this encoding

<div>

    let n : integer{} = UInt(Rn);
    let datasize : integer{} = 32 << UInt(sf);
    let condition : bits(4) = cond;
    var flags : bits(4) = nzcv;
    let imm : bits(datasize) = ZeroExtend{datasize}(imm5);

</div>

###### Assembler Symbols

\<Wn\>  
<a href="" id="isa_ccmn_imm_wnorwzr">​</a>

Is the 32-bit name of the general-purpose source register, encoded in the “Rn” field.

<!-- -->

\<imm\>  
<a href="" id="isa_ccmn_imm_imm__19">​</a>

Is a five bit unsigned (positive) immediate encoded in the “imm5” field.

<!-- -->

\<nzcv\>  
<a href="" id="isa_ccmn_imm_nzcv">​</a>

Is the flag bit specifier, an immediate in the range 0 to 15, giving the alternative state for the 4-bit NZCV condition flags, encoded in the “nzcv” field.

<!-- -->

\<cond\>  
<a href="" id="isa_ccmn_imm_cond_option">​</a>

Is one of the standard conditions, encoded in the standard way, and encoded in “cond”:

| **cond** | **\<cond\>** |
|----------|--------------|
| `0000`   | `EQ`         |
| `0001`   | `NE`         |
| `0010`   | `CS|HS`      |
| `0011`   | `CC|LO`      |
| `0100`   | `MI`         |
| `0101`   | `PL`         |
| `0110`   | `VS`         |
| `0111`   | `VC`         |
| `1000`   | `HI`         |
| `1001`   | `LS`         |
| `1010`   | `GE`         |
| `1011`   | `LT`         |
| `1100`   | `GT`         |
| `1101`   | `LE`         |
| `1110`   | `AL`         |
| `1111`   | `NV`         |

<!-- -->

\<Xn\>  
<a href="" id="isa_ccmn_imm_xnorxzr__11">​</a>

Is the 64-bit name of the general-purpose source register, encoded in the “Rn” field.

###### Operation

<div>

    if ConditionHolds(condition) then
        let operand1 : bits(datasize) = X{datasize}(n);
        let operand2 : bits(datasize) = imm;
        (-, flags) = AddWithCarry{datasize}(operand1, operand2, ‘0’);
    end;
    PSTATE.[N,Z,C,V] = flags;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
