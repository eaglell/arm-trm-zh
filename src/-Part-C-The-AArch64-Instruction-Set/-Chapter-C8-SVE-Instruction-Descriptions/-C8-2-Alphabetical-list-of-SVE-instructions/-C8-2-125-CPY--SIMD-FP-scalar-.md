##### ​C8.2.125 CPY
(SIMD&FP scalar)

##### C8.2.125 CPY (SIMD&FP scalar)

Copy SIMD&FP scalar register to vector elements (predicated)

This instruction copies the SIMD & floating-point scalar source register to each Active element in the destination vector. Inactive elements in the destination vector register remain unmodified.

This instruction is used by the alias <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-471-MOV--SIMD-FP-scalar--predicated-?lang=en#isa_mov_cpy_z_p_v" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-471-MOV--SIMD-FP-scalar--predicated-?lang=en#isa_mov_cpy_z_p_v">MOV (SIMD&amp;FP scalar, predicated)</a>.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8af0d?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8af0d" />

</div>

###### Encoding

<div>

    CPY  <Zd>.<T>, <Pg>/M, <V><n>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Vn);
    let d : integer = UInt(Zd);

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_cpy_z_p_v_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<T\>  
<a href="" id="isa_cpy_z_p_v_t__30">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<Pg\>  
<a href="" id="isa_cpy_z_p_v_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<V\>  
<a href="" id="isa_cpy_z_p_v_v__3">​</a>

Is a width specifier, encoded in “size”:

| **size** | **\<V\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<n\>  
<a href="" id="isa_cpy_z_p_v_n__4">​</a>

Is the number \[0-31\] of the source SIMD&FP register, encoded in the “Vn” field.

###### Alias Conditions

| **Alias**                          | **Is preferred when** |
|------------------------------------|-----------------------|
| `MOV (SIMD&FP scalar, predicated)` | `Unconditionally`     |

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer{} = VL DIV esize;
    let mask : bits(PL) = P{PL}(g);
    let operand1 : bits(esize) = (if AnyActiveElement{PL}(mask, esize) then
                                  V{esize}(n) else Zeros{esize});
    var result : bits(VL) = Z{VL}(d);
    for e = 0 to elements-1 do
        if ActivePredicateElement{PL}(mask, e, esize) then
            result = SetElem{VL, esize}(result, e, operand1);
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
