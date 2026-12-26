##### ​C9.2.163
LUTI4 (four registers, 8-bit)

##### C9.2.163 LUTI4 (four registers, 8-bit)

Lookup table read with 4-bit indexes and 8-bit elements (four registers)

This instruction copies 8-bit elements from ZT0 to four destination vectors using packed 4-bit indexes in the two source vectors.

This instruction is unpredicated.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-163-LUTI4--four-registers--8-bit-?lang=en#isa_luti4_mz4_ztmz2_iclass_consecutive" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-163-LUTI4--four-registers--8-bit-?lang=en#isa_luti4_mz4_ztmz2_iclass_consecutive">Consecutive</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-163-LUTI4--four-registers--8-bit-?lang=en#isa_luti4_mz4_ztmz2_iclass_strided" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-163-LUTI4--four-registers--8-bit-?lang=en#isa_luti4_mz4_ztmz2_iclass_strided">Strided</a>

###### Consecutive

###### (FEAT_SME_LUTv2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ab5f?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ab5f" />

</div>

###### Encoding

<div>

    LUTI4  { <Zd1>.B-<Zd4>.B }, ZT0, { <Zn1>-<Zn2> }

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME_LUTv2) then EndOfDecode(Decode_UNDEF); end;
    if size != ‘00’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let isize : integer{} = 4;
    let n : integer = UInt(Zn::‘0’);
    let dstride : integer = 1;
    let d : integer = UInt(Zd::‘00’);
    let nreg : integer{} = 4;

</div>

###### Strided

###### (FEAT_SME2p1 && FEAT_SME_LUTv2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a94a?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a94a" />

</div>

###### Encoding

<div>

    LUTI4  { <Zd1>.B, <Zd2>.B, <Zd3>.B, <Zd4>.B }, ZT0, { <Zn1>-<Zn2> }

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2p1) || !IsFeatureImplemented(FEAT_SME_LUTv2) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size != ‘00’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let isize : integer{} = 4;
    let n : integer = UInt(Zn::‘0’);
    let dstride : integer = 4;
    let d : integer = UInt(D::‘00’::Zd);
    let nreg : integer{} = 4;

</div>

###### Assembler Symbols

\<Zd1\>  
<a href="" id="isa_luti4_mz4_ztmz2_zd1__2">​</a>

For the “Consecutive” variant: is the name of the first scalable vector register of the destination multi-vector group, encoded as “Zd” times 4.

<a href="" id="isa_luti4_mz4_ztmz2_zd1__4">​</a>

For the “Strided” variant: is the name of the first scalable vector register Z0-Z3 or Z16-Z19 of the destination multi-vector group, encoded as “D:`'00'`:Zd”.

<!-- -->

\<Zd4\>  
<a href="" id="isa_luti4_mz4_ztmz2_zd4">​</a>

For the “Consecutive” variant: is the name of the fourth scalable vector register of the destination multi-vector group, encoded as “Zd” times 4 plus 3.

<a href="" id="isa_luti4_mz4_ztmz2_zd4__2">​</a>

For the “Strided” variant: is the name of the fourth scalable vector register Z12-Z15 or Z28-Z31 of the destination multi-vector group, encoded as “D:`'11'`:Zd”.

<!-- -->

\<Zn1\>  
<a href="" id="isa_luti4_mz4_ztmz2_zn1__4">​</a>

Is the name of the first scalable vector register of the source multi-vector group, encoded as “Zn” times 2.

<!-- -->

\<Zn2\>  
<a href="" id="isa_luti4_mz4_ztmz2_zn2__3">​</a>

Is the name of the second scalable vector register of the source multi-vector group, encoded as “Zn” times 2 plus 1.

<!-- -->

\<Zd2\>  
<a href="" id="isa_luti4_mz4_ztmz2_zd2__3">​</a>

Is the name of the second scalable vector register Z4-Z7 or Z20-Z23 of the destination multi-vector group, encoded as “D:`'01'`:Zd”.

<!-- -->

\<Zd3\>  
<a href="" id="isa_luti4_mz4_ztmz2_zd3">​</a>

Is the name of the third scalable vector register Z8-Z11 or Z24-Z27 of the destination multi-vector group, encoded as “D:`'10'`:Zd”.

###### Operation

<div>

    CheckStreamingSVEEnabled();
    CheckSMEZT0Enabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV esize;
    let indexes : bits(2 * VL) = Z{VL}(n+1) :: Z{VL}(n);
    var dst : integer = d;
    let table : bits(512) = ZT0{512}();
    for r = 0 to nreg-1 do
        let base : integer{} = r * elements;
        var result : bits(VL);
        for e = 0 to elements-1 do
            let index : integer{} = UInt(GetElem{isize, 2 * VL}(indexes, base+e));
            let element : bits(32) = GetElem{32, 512}(table, index);
            result = SetElem{VL, esize}(result, e, element[esize-1:0]);
        end;
        Z{VL}(dst) = result;
        dst = dst + dstride;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
