##### ​C8.2.952 ZIP1,
ZIP2 (predicates)

##### C8.2.952 ZIP1, ZIP2 (predicates)

Interleave elements from two half predicates

This instruction interleaves alternating elements from the lowest or highest halves of the first and second source predicates, and places the values in the destination predicate. This instruction is unpredicated.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-952-ZIP1--ZIP2--predicates-?lang=en#isa_zip1_p_pp_iclass_high_halves" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-952-ZIP1--ZIP2--predicates-?lang=en#isa_zip1_p_pp_iclass_high_halves">High halves</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-952-ZIP1--ZIP2--predicates-?lang=en#isa_zip1_p_pp_iclass_low_halves" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-952-ZIP1--ZIP2--predicates-?lang=en#isa_zip1_p_pp_iclass_low_halves">Low halves</a>

###### High halves

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89e96?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89e96" />

</div>

###### Encoding

<div>

    ZIP2  <Pd>.<T>, <Pn>.<T>, <Pm>.<T>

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
    let part : integer = 1;

</div>

###### Low halves

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89d93?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89d93" />

</div>

###### Encoding

<div>

    ZIP1  <Pd>.<T>, <Pn>.<T>, <Pm>.<T>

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
    let part : integer = 0;

</div>

###### Assembler Symbols

\<Pd\>  
<a href="" id="isa_zip1_p_pp_pd">​</a>

Is the name of the destination scalable predicate register, encoded in the “Pd” field.

<!-- -->

\<T\>  
<a href="" id="isa_zip1_p_pp_t__100">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<Pn\>  
<a href="" id="isa_zip1_p_pp_pn__2">​</a>

Is the name of the first source scalable predicate register, encoded in the “Pn” field.

<!-- -->

\<Pm\>  
<a href="" id="isa_zip1_p_pp_pm__2">​</a>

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
    let base : integer = part * pairs;
    for p = 0 to pairs-1 do
        result = SetElem{PL, esize DIV 8}(result, 2*p+0,
                                          operand1[((esize DIV 8) * (base+p)) +: esize DIV 8]);
        result = SetElem{PL, esize DIV 8}(result, 2*p+1,
                                          operand2[((esize DIV 8) * (base+p)) +: esize DIV 8]);
    end;
    P{PL}(d) = result;

</div>
