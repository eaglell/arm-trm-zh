##### ​C8.2.843
UMINP

##### C8.2.843 UMINP

Unsigned minimum pairwise

This instruction calculates the minimum value of each pair of adjacent unsigned integer elements within each source vector, and interleaves the results from corresponding lanes. The interleaved result values are destructively placed in the first source vector.

###### SVE2

###### (FEAT_SVE2 \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89a35?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89a35" />

</div>

###### Encoding

<div>

    UMINP  <Zdn>.<T>, <Pg>/M, <Zdn>.<T>, <Zm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let m : integer = UInt(Zm);
    let dn : integer = UInt(Zdn);

</div>

###### Assembler Symbols

\<Zdn\>  
<a href="" id="isa_uminp_z_p_zz_zdn">​</a>

Is the name of the first source and destination scalable vector register, encoded in the “Zdn” field.

<!-- -->

\<T\>  
<a href="" id="isa_uminp_z_p_zz_t__3">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<Pg\>  
<a href="" id="isa_uminp_z_p_zz_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_uminp_z_p_zz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer{} = VL DIV esize;
    let mask : bits(PL) = P{PL}(g);
    let operand1 : bits(VL) = Z{VL}(dn);
    let operand2 : bits(VL) = if AnyActiveElement{PL}(mask, esize) then Z{VL}(m) else Zeros{VL};
    var result : bits(VL);
    var element1 : integer;
    var element2 : integer;
    for e = 0 to elements-1 do
        if !ActivePredicateElement{PL}(mask, e, esize) then
            let op1elt : bits(esize) = GetElem{esize, VL}(operand1, e);
            result = SetElem{VL, esize}(result, e, op1elt);
        else
            if IsEven(e) then
                element1 = UInt(GetElem{esize, VL}(operand1, e + 0));
                element2 = UInt(GetElem{esize, VL}(operand1, e + 1));
            else
                element1 = UInt(GetElem{esize, VL}(operand2, e - 1));
                element2 = UInt(GetElem{esize, VL}(operand2, e + 0));
            end;
            let res : integer = Min(element1, element2);
            result = SetElem{VL, esize}(result, e, res[esize-1:0]);
        end;
    end;
    Z{VL}(dn) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
