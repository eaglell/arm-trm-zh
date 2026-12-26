##### ​C9.2.166
LUTI6 (vector, 16-bit)

##### C9.2.166 LUTI6 (vector, 16-bit)

Lookup table read with 6-bit indexes (16-bit)

This instruction copies indexed 16-bit elements from the low 512 bits of the two table vectors to four destination vectors using packed 6-bit indexes in the low or high one and a half vector segment of the two source vectors. The source vectors segment consumed in order to fill the destination vectors is selected by the source vector segment index. This instruction is unpredicated. This instruction requires that the Effective SVE vector length is at least 512 bits.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-166-LUTI6--vector--16-bit-?lang=en#isa_luti6_mz4_zmz2_iclass_consecutive" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-166-LUTI6--vector--16-bit-?lang=en#isa_luti6_mz4_zmz2_iclass_consecutive">Consecutive</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-166-LUTI6--vector--16-bit-?lang=en#isa_luti6_mz4_zmz2_iclass_strided" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-166-LUTI6--vector--16-bit-?lang=en#isa_luti6_mz4_zmz2_iclass_strided">Strided</a>

###### Consecutive

###### (FEAT_SME2p3)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed8981e?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed8981e" />

</div>

###### Encoding

<div>

    LUTI6  { <Zd1>.H-<Zd4>.H }, { <Zn1>.H, <Zn2>.H }, { <Zm1>-<Zm2> }[<index>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2p3) then EndOfDecode(Decode_UNDEF); end;
    if MaxImplementedSVL() < 512 then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 16;
    let isize : integer{} = 6;
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let dstride : integer = 1;
    let d : integer = UInt(Zd::‘00’);
    let select : integer = UInt(i1);

</div>

###### Strided

###### (FEAT_SME2p3)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a47d?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a47d" />

</div>

###### Encoding

<div>

    LUTI6  { <Zd1>.H, <Zd2>.H, <Zd3>.H, <Zd4>.H }, { <Zn1>.H, <Zn2>.H }, { <Zm1>-<Zm2> }[<index>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2p3) then EndOfDecode(Decode_UNDEF); end;
    if MaxImplementedSVL() < 512 then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 16;
    let isize : integer{} = 6;
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let dstride : integer = 4;
    let d : integer = UInt(D::‘00’::Zd);
    let select : integer = UInt(i1);

</div>

###### Assembler Symbols

\<Zd1\>  
<a href="" id="isa_luti6_mz4_zmz2_zd1__2">​</a>

For the “Consecutive” variant: is the name of the first scalable vector register of the destination multi-vector group, encoded as “Zd” times 4.

<a href="" id="isa_luti6_mz4_zmz2_zd1__4">​</a>

For the “Strided” variant: is the name of the first scalable vector register Z0-Z3 or Z16-Z19 of the destination multi-vector group, encoded as “D:`'00'`:Zd”.

<!-- -->

\<Zd4\>  
<a href="" id="isa_luti6_mz4_zmz2_zd4">​</a>

For the “Consecutive” variant: is the name of the fourth scalable vector register of the destination multi-vector group, encoded as “Zd” times 4 plus 3.

<a href="" id="isa_luti6_mz4_zmz2_zd4__2">​</a>

For the “Strided” variant: is the name of the fourth scalable vector register Z12-Z15 or Z28-Z31 of the destination multi-vector group, encoded as “D:`'11'`:Zd”.

<!-- -->

\<Zn1\>  
<a href="" id="isa_luti6_mz4_zmz2_zn1__7">​</a>

Is the name of the first table vector register, encoded as “Zn”.

<!-- -->

\<Zn2\>  
<a href="" id="isa_luti6_mz4_zmz2_zn2__5">​</a>

Is the name of the second table vector register, encoded as “Zn” plus 1 modulo 32.

<!-- -->

\<Zm1\>  
<a href="" id="isa_luti6_mz4_zmz2_zm1__5">​</a>

Is the name of the first scalable vector register of the source multi-vector group, encoded as “Zm”.

<!-- -->

\<Zm2\>  
<a href="" id="isa_luti6_mz4_zmz2_zm2__3">​</a>

Is the name of the second scalable vector register of the source multi-vector group, encoded as “Zm” plus 1 modulo 32.

<!-- -->

\<index\>  
<a href="" id="isa_luti6_mz4_zmz2_index__30">​</a>

Is the vector segment index, in the range 0 to 1, encoded in the “i1” field.

<!-- -->

\<Zd2\>  
<a href="" id="isa_luti6_mz4_zmz2_zd2__3">​</a>

Is the name of the second scalable vector register Z4-Z7 or Z20-Z23 of the destination multi-vector group, encoded as “D:`'01'`:Zd”.

<!-- -->

\<Zd3\>  
<a href="" id="isa_luti6_mz4_zmz2_zd3">​</a>

Is the name of the third scalable vector register Z8-Z11 or Z24-Z27 of the destination multi-vector group, encoded as “D:`'10'`:Zd”.

###### Operation

<div>

    CheckStreamingSVEEnabled();
    let VL : integer{} = CurrentVL();
    if VL < 512 then EndOfDecode(Decode_UNDEF); end;
    let elements : integer{} = VL DIV esize;
    let operand : bits(2*VL) = Z{VL}((m+1) MOD 32) :: Z{VL}(m);
    let idxsize : integer{} = VL + VL DIV 2;
    let idxpos : integer{} = if select == 1 then VL DIV 2 else 0;
    let indexes : bits(idxsize) = operand[idxpos+:idxsize];
    let table : bits(1024) = Z{VL}((n+1) MOD 32)[511:0] :: Z{VL}(n)[511:0];
    var dst : integer = d;
    var result : bits(VL);
    for r = 0 to 3 do
        let base : integer{} = r * elements;
        for e = 0 to elements-1 do
            let index : integer{} = UInt(GetElem{isize, idxsize}(indexes, base+e));
            let element : bits(esize) = GetElem{esize, 1024}(table, index);
            result = SetElem{VL, esize}(result, e, element);
        end;
        Z{VL}(dst) = result;
        dst = dst + dstride;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
