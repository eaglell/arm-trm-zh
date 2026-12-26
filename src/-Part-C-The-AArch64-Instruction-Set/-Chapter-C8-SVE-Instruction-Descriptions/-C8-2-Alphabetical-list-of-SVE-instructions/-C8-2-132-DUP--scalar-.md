##### ​C8.2.132 DUP
(scalar)

##### C8.2.132 DUP (scalar)

Broadcast general-purpose register to vector elements (unpredicated)

This instruction unconditionally broadcasts the general-purpose scalar source register into each element of the destination vector. This instruction is unpredicated.

This instruction is used by the alias <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-473-MOV--scalar--unpredicated-?lang=en#isa_mov_dup_z_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-473-MOV--scalar--unpredicated-?lang=en#isa_mov_dup_z_r">MOV (scalar, unpredicated)</a>.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b225?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b225" />

</div>

###### Encoding for the 8-bit variant

Applies when `(size == '00')`

<div>

    DUP  <Zd>.B, <Wn|WSP>

</div>

###### Encoding for the 16-bit variant

Applies when `(size == '01')`

<div>

    DUP  <Zd>.H, <Wn|WSP>

</div>

###### Encoding for the 32-bit variant

Applies when `(size == '10')`

<div>

    DUP  <Zd>.S, <Wn|WSP>

</div>

###### Encoding for the 64-bit variant

Applies when `(size == '11')`

<div>

    DUP  <Zd>.D, <Xn|SP>

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let n : integer = UInt(Rn);
    let d : integer = UInt(Zd);

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_dup_z_r_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<Wn\|WSP\>  
<a href="" id="isa_dup_z_r_wnwsp_option">​</a>

Is the 32-bit name of the source general-purpose register or stack pointer, encoded in the “Rn” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_dup_z_r_xnsp__2">​</a>

Is the 64-bit name of the source general-purpose register or stack pointer, encoded in the “Rn” field.

###### Alias Conditions

| **Alias**                    | **Is preferred when** |
|------------------------------|-----------------------|
| `MOV (scalar, unpredicated)` | `Unconditionally`     |

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV esize;
    var operand : bits(64);
    if n == 31 then
        operand = SP{64}();
    else
        operand = X{64}(n);
    end;
    var result : bits(VL);
    for e = 0 to elements-1 do
        result = SetElem{VL, esize}(result, e, operand[esize-1:0]);
    end;
    Z{VL}(d) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
