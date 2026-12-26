##### ​C8.2.458
LUTI6 (8-bit)

##### C8.2.458 LUTI6 (8-bit)

Lookup table read with 6-bit indexes (8-bit)

This instruction copies indexed 8-bit elements from the low 256 bits of the two table vectors to the destination vector using packed 6-bit indexes from the bottom three quarters of the source vector.

This instruction is unpredicated.

This instruction requires that the Effective SVE vector length is at least 256 bits.

This instruction is illegal when executed in Streaming SVE mode, unless FEAT_SME_FA64 is implemented and enabled.

###### SVE2

###### (FEAT_SVE2p3)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ae42?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ae42" />

</div>

###### Encoding

<div>

    LUTI6  <Zd>.B, { <Zn1>.B, <Zn2>.B }, <Zm>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2p3) then EndOfDecode(Decode_UNDEF);
    end;
    if MaxImplementedVL() < 256 then EndOfDecode(Decode_UNDEF); end;
    let isize : integer{} = 6;
    let esize : integer{} = 8;
    let m : integer = UInt(Zm);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_luti6_z_zzz_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<Zn1\>  
<a href="" id="isa_luti6_z_zzz_zn1__7">​</a>

Is the name of the first table vector register, encoded as “Zn”.

<!-- -->

\<Zn2\>  
<a href="" id="isa_luti6_z_zzz_zn2__5">​</a>

Is the name of the second table vector register, encoded as “Zn” plus 1 modulo 32.

<!-- -->

\<Zm\>  
<a href="" id="isa_luti6_z_zzz_zm__5">​</a>

Is the name of the source scalable vector register, encoded in the “Zm” field.

###### Operation

<div>

    CheckNonStreamingSVEEnabled();
    let VL : integer{} = CurrentVL();
    if VL < 256 then EndOfDecode(Decode_UNDEF); end;
    let elements : integer{} = VL DIV esize;
    let idxsize : integer{} = elements * isize;
    let indexes : bits(idxsize) = Z{VL}(m)[idxsize-1:0]; // Only bottom 3/4 used
    let table : bits(512)  = Z{VL}((n+1) MOD 32)[255:0] :: Z{VL}(n+0)[255:0];
    var result : bits(VL);
    for e = 0 to elements-1 do
        let index : integer{} = UInt(GetElem{isize, idxsize}(indexes, e));
        let res : bits(esize) = GetElem{esize, 512}(table, index);
        result = SetElem{VL, esize}(result, e, res);
    end;
    Z{VL}(d) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
