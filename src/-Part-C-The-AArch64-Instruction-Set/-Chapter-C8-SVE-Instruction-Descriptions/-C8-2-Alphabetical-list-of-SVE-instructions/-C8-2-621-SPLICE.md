##### ​C8.2.621
SPLICE

##### C8.2.621 SPLICE

Splice two vectors under predicate control

This instruction selects a region from the first source vector and copies it to the lowest-numbered elements of the result. Any remaining elements of the result are set to a copy of the lowest-numbered elements from the second source vector. The region is selected using the first and last true elements in the vector select predicate register. The result is destructively placed in the destination and first source vector, or constructively placed in the destination vector.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-621-SPLICE?lang=en#isa_splice_z_p_zz_iclass_constructive" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-621-SPLICE?lang=en#isa_splice_z_p_zz_iclass_constructive">Constructive</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-621-SPLICE?lang=en#isa_splice_z_p_zz_iclass_destructive" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-621-SPLICE?lang=en#isa_splice_z_p_zz_iclass_destructive">Destructive</a>

###### Constructive

###### (FEAT_SVE2 \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8acf4?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8acf4" />

</div>

###### Encoding

<div>

    SPLICE  <Zd>.<T>, <Pv>, { <Zn1>.<T>, <Zn2>.<T> }

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let v : integer = UInt(Pv);
    let dst : integer = UInt(Zd);
    let s1 : integer = UInt(Zn);
    let s2 : integer = (s1 + 1) MOD 32;

</div>

###### Destructive

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ad36?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ad36" />

</div>

###### Encoding

<div>

    SPLICE  <Zdn>.<T>, <Pv>, <Zdn>.<T>, <Zm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let v : integer = UInt(Pv);
    let dst : integer = UInt(Zdn);
    let s1 : integer = dst;
    let s2 : integer = UInt(Zm);

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_splice_z_p_zz_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<T\>  
<a href="" id="isa_splice_z_p_zz_t__86">​</a> <a href="" id="isa_splice_z_p_zz_t__87">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<Pv\>  
<a href="" id="isa_splice_z_p_zz_pv__2">​</a>

Is the name of the vector select predicate register P0-P7, encoded in the “Pv” field.

<!-- -->

\<Zn1\>  
<a href="" id="isa_splice_z_p_zz_zn1__5">​</a>

Is the name of the first scalable vector register of the source multi-vector group, encoded in the “Zn” field.

<!-- -->

\<Zn2\>  
<a href="" id="isa_splice_z_p_zz_zn2__4">​</a>

Is the name of the second scalable vector register of the source multi-vector group, encoded in the “Zn” field.

<!-- -->

\<Zdn\>  
<a href="" id="isa_splice_z_p_zz_zdn">​</a>

Is the name of the first source and destination scalable vector register, encoded in the “Zdn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_splice_z_p_zz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer = VL DIV esize;
    let mask : bits(PL) = P{PL}(v);
    let operand1 : bits(VL) = if AnyActiveElement{PL}(mask, esize) then Z{VL}(s1) else Zeros{VL};
    let operand2 : bits(VL) = Z{VL}(s2);
    var result : bits(VL);
    var x : integer = 0;
    var active : boolean = FALSE;
    let lastnum : integer = LastActiveElement{PL}(mask, esize);
    if lastnum >= 0 then
        for e = 0 to lastnum do
            active = active || ActivePredicateElement{PL}(mask, e, esize);
            if active then
                result = SetElem{VL, esize}(result, x, GetElem{esize, VL}(operand1, e));
                x = x + 1;
            end;
        end;
    end;
    let nelements : integer = (elements - x) - 1;
    for e = 0 to nelements do
        result = SetElem{VL, esize}(result, x, GetElem{esize, VL}(operand2, e));
        x = x + 1;
    end;
    Z{VL}(dst) = result;

</div>

###### Operational Information

For the Destructive variant:

The destructive variant of this instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and the destructive variant of this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
