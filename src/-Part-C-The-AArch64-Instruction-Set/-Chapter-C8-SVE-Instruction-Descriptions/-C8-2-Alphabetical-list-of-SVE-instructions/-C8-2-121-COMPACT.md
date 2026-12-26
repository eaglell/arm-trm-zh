##### ​C8.2.121
COMPACT

##### C8.2.121 COMPACT

Copy Active vector elements to lower-numbered elements

This instruction copies Active elements from the source vector to consecutive elements of the destination vector, in increasing order of element number, and sets any remaining elements to zero.

This instruction is illegal when executed in Streaming SVE mode, unless FEAT_SME_FA64 is implemented and enabled, or FEAT_SME2p2 is implemented.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-121-COMPACT?lang=en#isa_compact_z_p_z_iclass_byte_and_halfword" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-121-COMPACT?lang=en#isa_compact_z_p_z_iclass_byte_and_halfword">Byte and halfword</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-121-COMPACT?lang=en#isa_compact_z_p_z_iclass_word_and_doubleword" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-121-COMPACT?lang=en#isa_compact_z_p_z_iclass_word_and_doubleword">Word and doubleword</a>

###### Byte and halfword

###### (FEAT_SVE2p2 \|\| FEAT_SME2p2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89d68?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89d68" />

</div>

###### Encoding

<div>

    COMPACT  <Zd>.<T>, <Pg>, <Zn>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2p2) && !IsFeatureImplemented(FEAT_SME2p2) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(sz);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);

</div>

###### Word and doubleword

###### (FEAT_SVE \|\| FEAT_SME2p2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a603?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a603" />

</div>

###### Encoding

<div>

    COMPACT  <Zd>.<T>, <Pg>, <Zn>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME2p2) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 32 << UInt(sz);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_compact_z_p_z_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<T\>  
<a href="" id="isa_compact_z_p_z_t_bh">​</a>

For the “Byte and halfword” variant: is the size specifier, encoded in “sz”:

| **sz** | **\<T\>** |
|--------|-----------|
| `0`    | `B`       |
| `1`    | `H`       |

<a href="" id="isa_compact_z_p_z_t_sd">​</a>

For the “Word and doubleword” variant: is the size specifier, encoded in “sz”:

| **sz** | **\<T\>** |
|--------|-----------|
| `0`    | `S`       |
| `1`    | `D`       |

<!-- -->

\<Pg\>  
<a href="" id="isa_compact_z_p_z_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_compact_z_p_z_zn">​</a>

Is the name of the source scalable vector register, encoded in the “Zn” field.

###### Operation

<div>

    if IsFeatureImplemented(FEAT_SME2p2) then
        CheckSVEEnabled();
    else
        CheckNonStreamingSVEEnabled();
    end;
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer{} = VL DIV esize;
    let mask : bits(PL) = P{PL}(g);
    let operand1 : bits(VL) = if AnyActiveElement{PL}(mask, esize) then Z{VL}(n) else Zeros{VL};
    var result : bits(VL) = Zeros{VL};
    var x : integer = 0;
    for e = 0 to elements-1 do
        if ActivePredicateElement{PL}(mask, e, esize) then
            let element : bits(esize) = GetElem{esize, VL}(operand1, e);
            result = SetElem{VL, esize}(result, x, element);
            x = x + 1;
        end;
    end;
    Z{VL}(d) = result;

</div>
