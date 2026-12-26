##### ​C8.2.124 CPY
(scalar)

##### C8.2.124 CPY (scalar)

Copy general-purpose register to vector elements (predicated)

This instruction copies the general-purpose scalar source register to each Active element in the destination vector. Inactive elements in the destination vector register remain unmodified.

This instruction is used by the alias <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-470-MOV--scalar--predicated-?lang=en#isa_mov_cpy_z_p_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-470-MOV--scalar--predicated-?lang=en#isa_mov_cpy_z_p_r">MOV (scalar, predicated)</a>.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a274?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a274" />

</div>

###### Encoding for the 8-bit variant

Applies when `(size == '00')`

<div>

    CPY  <Zd>.B, <Pg>/M, <Wn|WSP>

</div>

###### Encoding for the 16-bit variant

Applies when `(size == '01')`

<div>

    CPY  <Zd>.H, <Pg>/M, <Wn|WSP>

</div>

###### Encoding for the 32-bit variant

Applies when `(size == '10')`

<div>

    CPY  <Zd>.S, <Pg>/M, <Wn|WSP>

</div>

###### Encoding for the 64-bit variant

Applies when `(size == '11')`

<div>

    CPY  <Zd>.D, <Pg>/M, <Xn|SP>

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Rn);
    let d : integer = UInt(Zd);

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_cpy_z_p_r_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<Pg\>  
<a href="" id="isa_cpy_z_p_r_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<Wn\|WSP\>  
<a href="" id="isa_cpy_z_p_r_wnwsp_option">​</a>

Is the 32-bit name of the source general-purpose register or stack pointer, encoded in the “Rn” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_cpy_z_p_r_xnsp__2">​</a>

Is the 64-bit name of the source general-purpose register or stack pointer, encoded in the “Rn” field.

###### Alias Conditions

| **Alias**                  | **Is preferred when** |
|----------------------------|-----------------------|
| `MOV (scalar, predicated)` | `Unconditionally`     |

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer{} = VL DIV esize;
    let mask : bits(PL) = P{PL}(g);
    var result : bits(VL) = Z{VL}(d);
    if AnyActiveElement{PL}(mask, esize) then
        var operand1 : bits(64);
        if n == 31 then
            operand1 = SP{64}();
        else
            operand1 = X{64}(n);
        end;
        for e = 0 to elements-1 do
            if ActivePredicateElement{PL}(mask, e, esize) then
                result = SetElem{VL, esize}(result, e, operand1[esize-1:0]);
            end;
        end;
    end;
    Z{VL}(d) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` can be predicated or unpredicated.
- A predicated `MOVPRFX` must use the same governing predicate register as this instruction.
- A predicated `MOVPRFX` must use the larger of the destination element size and first source element size in the preferred disassembly of this instruction.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
