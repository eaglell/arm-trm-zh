##### ​C8.2.920 UZP1,
UZP2 (predicates)

##### C8.2.920 UZP1, UZP2 (predicates)

Concatenate even or odd elements from two predicates

This instruction concatenates adjacent even-numbered or odd-numbered elements from the first and second source predicates, and places the values in the destination predicate. This instruction is unpredicated.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-920-UZP1--UZP2--predicates-?lang=en#isa_uzp1_p_pp_iclass_even" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-920-UZP1--UZP2--predicates-?lang=en#isa_uzp1_p_pp_iclass_even">Even</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-920-UZP1--UZP2--predicates-?lang=en#isa_uzp1_p_pp_iclass_odd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-920-UZP1--UZP2--predicates-?lang=en#isa_uzp1_p_pp_iclass_odd">Odd</a>

###### Even

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a94c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a94c" />

</div>

###### Encoding

<div>

    UZP1  <Pd>.<T>, <Pn>.<T>, <Pm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let n : integer = UInt(Pn);
    let m : integer = UInt(Pm);
    let d : integer = UInt(Pd);
    let part : integer{} = 0;

</div>

###### Odd

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b2a8?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b2a8" />

</div>

###### Encoding

<div>

    UZP2  <Pd>.<T>, <Pn>.<T>, <Pm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let n : integer = UInt(Pn);
    let m : integer = UInt(Pm);
    let d : integer = UInt(Pd);
    let part : integer{} = 1;

</div>

###### Assembler Symbols

\<Pd\>  
<a href="" id="isa_uzp1_p_pp_pd">​</a>

Is the name of the destination scalable predicate register, encoded in the “Pd” field.

<!-- -->

\<T\>  
<a href="" id="isa_uzp1_p_pp_t__100">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<Pn\>  
<a href="" id="isa_uzp1_p_pp_pn__2">​</a>

Is the name of the first source scalable predicate register, encoded in the “Pn” field.

<!-- -->

\<Pm\>  
<a href="" id="isa_uzp1_p_pp_pm__2">​</a>

Is the name of the second source scalable predicate register, encoded in the “Pm” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let pairs : integer{} = VL DIV (esize * 2);
    let operand1 : bits(PL) = P{PL}(n);
    let operand2 : bits(PL) = P{PL}(m);
    var result : bits(PL);
    for p = 0 to pairs - 1 do
        let op1elt : bits(esize DIV 8) = GetElem{esize DIV 8, PL}(operand1, 2*p+part);
        result = SetElem{PL, esize DIV 8}(result, p, op1elt);
    end;
    for p = 0 to pairs - 1 do
        let op2elt : bits(esize DIV 8) = GetElem{esize DIV 8, PL}(operand2, 2*p+part);
        result = SetElem{PL, esize DIV 8}(result, pairs+p, op2elt);
    end;
    P{PL}(d) = result;

</div>
