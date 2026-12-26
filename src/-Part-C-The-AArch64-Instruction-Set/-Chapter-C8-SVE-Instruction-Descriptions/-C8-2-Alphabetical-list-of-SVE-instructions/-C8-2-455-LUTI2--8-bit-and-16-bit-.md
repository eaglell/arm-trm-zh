##### ​C8.2.455
LUTI2 (8-bit and 16-bit)

##### C8.2.455 LUTI2 (8-bit and 16-bit)

Lookup table read with 2-bit indexes (8-bit and 16-bit)

This instruction copies indexed 8-bit or 16-bit elements from the low 128 bits of the table vector to the destination vector using packed 2-bit indexes from a segment of the source vector. A segment corresponds to a portion of the source vector that is consumed in order to fill the destination vector. The segment is selected by the vector segment index. This instruction is unpredicated.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-455-LUTI2--8-bit-and-16-bit-?lang=en#isa_luti2_z_zz_iclass_byte" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-455-LUTI2--8-bit-and-16-bit-?lang=en#isa_luti2_z_zz_iclass_byte">Byte</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-455-LUTI2--8-bit-and-16-bit-?lang=en#isa_luti2_z_zz_iclass_halfword" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-455-LUTI2--8-bit-and-16-bit-?lang=en#isa_luti2_z_zz_iclass_halfword">Halfword</a>

###### Byte

###### ((FEAT_SVE2 \|\| FEAT_SME2) && FEAT_LUT)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a3bf?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a3bf" />

</div>

###### Encoding

<div>

    LUTI2  <Zd>.B, { <Zn>.B }, <Zm>[<index>]

</div>

###### Decode for this encoding

<div>

    if ((!IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME2)) ||
          !IsFeatureImplemented(FEAT_LUT)) then EndOfDecode(Decode_UNDEF);
    end;
    let isize : integer{} = 2;
    let esize : integer{} = 8;
    let m : integer = UInt(Zm);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let part : integer{} = UInt(i2);

</div>

###### Halfword

###### ((FEAT_SVE2 \|\| FEAT_SME2) && FEAT_LUT)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89c7d?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89c7d" />

</div>

###### Encoding

<div>

    LUTI2  <Zd>.H, { <Zn>.H }, <Zm>[<index>]

</div>

###### Decode for this encoding

<div>

    if ((!IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME2)) ||
          !IsFeatureImplemented(FEAT_LUT)) then EndOfDecode(Decode_UNDEF);
    end;
    let isize : integer{} = 2;
    let esize : integer{} = 16;
    let m : integer = UInt(Zm);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let part : integer{} = UInt(i3h::i3l);

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_luti2_z_zz_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_luti2_z_zz_zn__4">​</a>

Is the name of the table vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_luti2_z_zz_zm__5">​</a>

Is the name of the source scalable vector register, encoded in the “Zm” field.

<!-- -->

\<index\>  
<a href="" id="isa_luti2_z_zz_index__27">​</a>

For the “Byte” variant: is the vector segment index, in the range 0 to 3, encoded in the “i2” field.

<a href="" id="isa_luti2_z_zz_index__29">​</a>

For the “Halfword” variant: is the vector segment index, in the range 0 to 7, encoded in the “i3h:i3l” fields.

###### Operation

<div>

    if IsFeatureImplemented(FEAT_SME2) then
        CheckSVEEnabled();
    else
        CheckNonStreamingSVEEnabled();
    end;
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV esize;
    let ibase : integer{} = elements * part;
    let indexes : bits(VL) = Z{VL}(m);
    let table : bits(VL)   = Z{VL}(n);
    var result : bits(VL);
    for e = 0 to elements-1 do
        let index : integer{} = UInt(GetElem{isize, VL}(indexes, ibase + e));
        let element : bits(esize) = GetElem{esize, VL}(table, index);
        result = SetElem{VL, esize}(result, e, element);
    end;
    Z{VL}(d) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
