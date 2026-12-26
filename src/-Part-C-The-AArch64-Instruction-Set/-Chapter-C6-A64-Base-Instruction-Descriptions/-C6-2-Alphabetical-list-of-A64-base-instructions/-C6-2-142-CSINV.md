##### ​C6.2.142 CSINV

##### C6.2.142 CSINV

Conditional select invert

This instruction returns, in the destination register, the value of the first source register if the condition is TRUE, and otherwise returns the bitwise inversion value of the second source register.

This instruction is used by the aliases <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-87-CINV?lang=en#isa_cinv_csinv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-87-CINV?lang=en#isa_cinv_csinv">CINV</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-140-CSETM?lang=en#isa_csetm_csinv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-140-CSETM?lang=en#isa_csetm_csinv">CSETM</a>.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89ff4?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89ff4" />

</div>

###### Encoding for the 32-bit variant

Applies when `(sf == '0')`

<div>

    CSINV  <Wd>, <Wn>, <Wm>, <cond>

</div>

###### Encoding for the 64-bit variant

Applies when `(sf == '1')`

<div>

    CSINV  <Xd>, <Xn>, <Xm>, <cond>

</div>

###### Decode for all variants of this encoding

<div>

    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rm);
    let datasize : integer{} = 32 << UInt(sf);
    let condition : bits(4) = cond;

</div>

###### Assembler Symbols

\<Wd\>  
<a href="" id="isa_csinv_wdorwzr">​</a>

Is the 32-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Wn\>  
<a href="" id="isa_csinv_wnorwzr__3">​</a>

Is the 32-bit name of the first general-purpose source register, encoded in the “Rn” field.

<!-- -->

\<Wm\>  
<a href="" id="isa_csinv_wmorwzr__2">​</a>

Is the 32-bit name of the second general-purpose source register, encoded in the “Rm” field.

<!-- -->

\<cond\>  
<a href="" id="isa_csinv_cond_option">​</a>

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

\<Xd\>  
<a href="" id="isa_csinv_xdorxzr__6">​</a>

Is the 64-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Xn\>  
<a href="" id="isa_csinv_xnorxzr__12">​</a>

Is the 64-bit name of the first general-purpose source register, encoded in the “Rn” field.

<!-- -->

\<Xm\>  
<a href="" id="isa_csinv_xmorxzr__4">​</a>

Is the 64-bit name of the second general-purpose source register, encoded in the “Rm” field.

###### Alias Conditions

| **Alias** | **Is preferred when**                                          |
|-----------|----------------------------------------------------------------|
| `CINV`    | `Rm != '11111' && Rn != '11111' && cond != '111x' && Rn == Rm` |
| `CSETM`   | `Rm == '11111' && Rn == '11111' && cond != '111x'`             |

###### Operation

<div>

    var result : bits(datasize);
    if ConditionHolds(condition) then
        result = X{datasize}(n);
    else
        result = NOT X{datasize}(m);
    end;
    X{datasize}(d) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
