##### ​C8.2.456
LUTI4 (8-bit and 16-bit)

##### C8.2.456 LUTI4 (8-bit and 16-bit)

Lookup table read with 4-bit indexes (8-bit and 16-bit)

This instruction copies indexed 8-bit or 16-bit elements from the low 128 or 256 bits of the table vector, or from the low 128 bits of the two table vectors to the destination vector using packed 4-bit indexes from a segment of the source vector. A segment corresponds to a portion of the source vector that is consumed in order to fill the destination vector. The segment is selected by the vector segment index. This instruction is unpredicated.

It has encodings from 3 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-456-LUTI4--8-bit-and-16-bit-?lang=en#isa_luti4_z_zz_iclass_byte_single_register_table" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-456-LUTI4--8-bit-and-16-bit-?lang=en#isa_luti4_z_zz_iclass_byte_single_register_table">Byte, single register table</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-456-LUTI4--8-bit-and-16-bit-?lang=en#isa_luti4_z_zz_iclass_halfword_two_register_table" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-456-LUTI4--8-bit-and-16-bit-?lang=en#isa_luti4_z_zz_iclass_halfword_two_register_table">Halfword, two register table</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-456-LUTI4--8-bit-and-16-bit-?lang=en#isa_luti4_z_zz_iclass_halfword_single_register_table" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-456-LUTI4--8-bit-and-16-bit-?lang=en#isa_luti4_z_zz_iclass_halfword_single_register_table">Halfword, single register table</a>

###### Byte, single register table

###### ((FEAT_SVE2 \|\| FEAT_SME2) && FEAT_LUT)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a90e?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a90e" />

</div>

###### Encoding

<div>

    LUTI4  <Zd>.B, { <Zn>.B }, <Zm>[<index>]

</div>

###### Decode for this encoding

<div>

    if ((!IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME2)) ||
          !IsFeatureImplemented(FEAT_LUT)) then EndOfDecode(Decode_UNDEF);
    end;
    let isize : integer{} = 4;
    let esize : integer{} = 8;
    let ntblr : integer{} = 1;
    let m : integer = UInt(Zm);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let part : integer{} = UInt(i1);

</div>

###### Halfword, two register table

###### ((FEAT_SVE2 \|\| FEAT_SME2) && FEAT_LUT)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a2e6?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a2e6" />

</div>

###### Encoding

<div>

    LUTI4  <Zd>.H, { <Zn1>.H, <Zn2>.H }, <Zm>[<index>]

</div>

###### Decode for this encoding

<div>

    if ((!IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME2)) ||
          !IsFeatureImplemented(FEAT_LUT)) then EndOfDecode(Decode_UNDEF);
    end;
    let isize : integer{} = 4;
    let esize : integer{} = 16;
    let ntblr : integer{} = 2;
    let m : integer = UInt(Zm);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let part : integer{} = UInt(i2);

</div>

###### Halfword, single register table

###### ((FEAT_SVE2 \|\| FEAT_SME2) && FEAT_LUT)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8abcd?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8abcd" />

</div>

###### Encoding

<div>

    LUTI4  <Zd>.H, { <Zn>.H }, <Zm>[<index>]

</div>

###### Decode for this encoding

<div>

    if ((!IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME2)) ||
          !IsFeatureImplemented(FEAT_LUT)) then EndOfDecode(Decode_UNDEF);
    end;
    if MaxImplementedAnyVL() < 256 then EndOfDecode(Decode_UNDEF); end;
    let isize : integer{} = 4;
    let esize : integer{} = 16;
    let ntblr : integer{} = 1;
    let m : integer = UInt(Zm);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let part : integer{} = UInt(i2);

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_luti4_z_zz_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_luti4_z_zz_zn__4">​</a>

Is the name of the table vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_luti4_z_zz_zm__5">​</a>

Is the name of the source scalable vector register, encoded in the “Zm” field.

<!-- -->

\<index\>  
<a href="" id="isa_luti4_z_zz_index__30">​</a>

For the “Byte, single register table” variant: is the vector segment index, in the range 0 to 1, encoded in the “i1” field.

<a href="" id="isa_luti4_z_zz_index__27">​</a>

For the “Halfword, single register table” and “Halfword, two register table” variants: is the vector segment index, in the range 0 to 3, encoded in the “i2” field.

<!-- -->

\<Zn1\>  
<a href="" id="isa_luti4_z_zz_zn1__7">​</a>

Is the name of the first table vector register, encoded as “Zn”.

<!-- -->

\<Zn2\>  
<a href="" id="isa_luti4_z_zz_zn2__5">​</a>

Is the name of the second table vector register, encoded as “Zn” plus 1 modulo 32.

###### Operation

<div>

    if IsFeatureImplemented(FEAT_SME2) then
        CheckSVEEnabled();
    else
        CheckNonStreamingSVEEnabled();
    end;
    let VL : integer{} = CurrentVL();
    if ntblr == 1 && esize == 16 && VL < 256 then EndOfDecode(Decode_UNDEF); end;
    let elements : integer{} = VL DIV esize;
    let tablesize : integer{} = if ntblr == 1 && esize == 16 then 256 else 128;
    let eltspertable : integer{} = tablesize DIV esize;
    let ibase : integer{} = elements * part;
    let indexes : bits(VL) = Z{VL}(m);
    let table1 : bits(VL)  = Z{VL}(n+0);
    let table2 : bits(VL)  = if ntblr == 2 then Z{VL}((n+1) MOD 32) else Zeros{VL};
    var result : bits(VL);
    var res : bits(esize);
    for e = 0 to elements-1 do
        let index : integer{} = UInt(GetElem{isize, VL}(indexes, ibase + e));
        if index < eltspertable then
            res = GetElem{esize, VL}(table1, index);
        else
            assert ntblr == 2;
            res = GetElem{esize, VL}(table2, index - eltspertable);
        end;
        result = SetElem{VL, esize}(result, e, res);
    end;
    Z{VL}(d) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
