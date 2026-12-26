##### ​C8.2.465 MLS
(vectors)

##### C8.2.465 MLS (vectors)

Multiply-subtract (predicated)

This instruction multiplies the Active elements of the first source vector by the corresponding elements of the second source vector, and subtracts the result from elements of the third source (addend) vector. The results are destructively placed in the destination and third source (addend) vector. Inactive elements in the destination vector register remain unmodified.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ae35?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ae35" />

</div>

###### Encoding

<div>

    MLS  <Zda>.<T>, <Pg>/M, <Zn>.<T>, <Zm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(Zda);
    let sub_op : boolean = TRUE;

</div>

###### Assembler Symbols

\<Zda\>  
<a href="" id="isa_mls_z_p_zzz_zda">​</a>

Is the name of the third source and destination scalable vector register, encoded in the “Zda” field.

<!-- -->

\<T\>  
<a href="" id="isa_mls_z_p_zzz_t__21">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<Pg\>  
<a href="" id="isa_mls_z_p_zzz_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_mls_z_p_zzz_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_mls_z_p_zzz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer{} = VL DIV esize;
    let mask : bits(PL) = P{PL}(g);
    let operand1 : bits(VL) = if AnyActiveElement{PL}(mask, esize) then Z{VL}(n) else Zeros{VL};
    let operand2 : bits(VL) = if AnyActiveElement{PL}(mask, esize) then Z{VL}(m) else Zeros{VL};
    let operand3 : bits(VL) = Z{VL}(da);
    var result : bits(VL);
    for e = 0 to elements-1 do
        if ActivePredicateElement{PL}(mask, e, esize) then
            let element1 : bits(esize) = GetElem{esize, VL}(operand1, e);
            let element2 : bits(esize) = GetElem{esize, VL}(operand2, e);
            let product : integer = UInt(element1) * UInt(element2);
            if sub_op then
                let element3 : bits(esize) = GetElem{esize, VL}(operand3, e);
                result = SetElem{VL, esize}(result, e, element3 - product);
            else
                let element3 : bits(esize) = GetElem{esize, VL}(operand3, e);
                result = SetElem{VL, esize}(result, e, element3 + product);
            end;
        else
            let op3elt : bits(esize) = GetElem{esize, VL}(operand3, e);
            result = SetElem{VL, esize}(result, e, op3elt);
        end;
    end;
    Z{VL}(da) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` can be predicated or unpredicated.
- A predicated `MOVPRFX` must use the same governing predicate register as this instruction.
- A predicated `MOVPRFX` must use the larger of the destination element size and first source element size in the preferred disassembly of this instruction.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
