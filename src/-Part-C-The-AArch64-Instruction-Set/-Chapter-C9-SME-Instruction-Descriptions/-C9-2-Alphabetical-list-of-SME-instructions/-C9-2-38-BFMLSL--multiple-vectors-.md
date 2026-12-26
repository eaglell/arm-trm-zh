##### ​C9.2.38
BFMLSL (multiple vectors)

##### C9.2.38 BFMLSL (multiple vectors)

Multi-vector BFloat16 multiply-subtract from single-precision

This instruction widens the BFloat16 elements of the two or four first and second source vectors to single-precision format and multiplies them. The products are subtracted without intermediate rounding from the corresponding single-precision destination ZA elements.

The double-vector group within each half of or each quarter of the ZA array is selected by the sum of the vector select register and offset range, modulo half or quarter the number of ZA array vectors.

The `vector group` symbol, `VGx2` or `VGx4`, indicates that the ZA operand consists of two or four ZA double-vector groups respectively. The vector group symbol is preferred for disassembly, but optional in assembler source code.

This instruction follows SME ZA-targeting floating-point behaviors.

This instruction is unpredicated.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-38-BFMLSL--multiple-vectors-?lang=en#isa_bfmlsl_za_zzw_iclass_two_za_double_vectors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-38-BFMLSL--multiple-vectors-?lang=en#isa_bfmlsl_za_zzw_iclass_two_za_double_vectors">Two ZA double-vectors</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-38-BFMLSL--multiple-vectors-?lang=en#isa_bfmlsl_za_zzw_iclass_four_za_double_vectors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-38-BFMLSL--multiple-vectors-?lang=en#isa_bfmlsl_za_zzw_iclass_four_za_double_vectors">Four ZA double-vectors</a>

###### Two ZA double-vectors

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ad3e?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ad3e" />

</div>

###### Encoding

<div>

    BFMLSL  ZA.S[<Wv>, <offs1>:<offs2>{, VGx2}], { <Zn1>.H-<Zn2>.H }, { <Zm1>.H-<Zm2>.H }

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
    let v : integer = UInt(‘010’::Rv);
    let n : integer = UInt(Zn::‘0’);
    let m : integer = UInt(Zm::‘0’);
    let offset : integer = UInt(o2::‘0’);
    let nreg : integer{} = 2;
    let esize : integer{} = 32;
    let hsize : integer{} = esize DIV 2;

</div>

###### Four ZA double-vectors

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ac1c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ac1c" />

</div>

###### Encoding

<div>

    BFMLSL  ZA.S[<Wv>, <offs1>:<offs2>{, VGx4}], { <Zn1>.H-<Zn4>.H }, { <Zm1>.H-<Zm4>.H }

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
    let v : integer = UInt(‘010’::Rv);
    let n : integer = UInt(Zn::‘00’);
    let m : integer = UInt(Zm::‘00’);
    let offset : integer = UInt(o2::‘0’);
    let nreg : integer{} = 4;
    let esize : integer{} = 32;
    let hsize : integer{} = esize DIV 2;

</div>

###### Assembler Symbols

\<Wv\>  
<a href="" id="isa_bfmlsl_za_zzw_wv">​</a>

Is the 32-bit name of the vector select register W8-W11, encoded as “Rv” plus 8.

<!-- -->

\<offs1\>  
<a href="" id="isa_bfmlsl_za_zzw_offs1__2">​</a>

Is the first vector select offset, encoded as “o2” times 2.

<!-- -->

\<offs2\>  
<a href="" id="isa_bfmlsl_za_zzw_offs2__2">​</a>

Is the second vector select offset, encoded as “o2” times 2 plus 1.

<!-- -->

\<Zn1\>  
<a href="" id="isa_bfmlsl_za_zzw_zn1__2">​</a>

For the “Two ZA double-vectors” variant: is the name of the first scalable vector register of the first source multi-vector group, encoded as “Zn” times 2.

<a href="" id="isa_bfmlsl_za_zzw_zn1__3">​</a>

For the “Four ZA double-vectors” variant: is the name of the first scalable vector register of the first source multi-vector group, encoded as “Zn” times 4.

<!-- -->

\<Zn2\>  
<a href="" id="isa_bfmlsl_za_zzw_zn2__2">​</a>

Is the name of the second scalable vector register of the first source multi-vector group, encoded as “Zn” times 2 plus 1.

<!-- -->

\<Zm1\>  
<a href="" id="isa_bfmlsl_za_zzw_zm1__3">​</a>

For the “Two ZA double-vectors” variant: is the name of the first scalable vector register of the second source multi-vector group, encoded as “Zm” times 2.

<a href="" id="isa_bfmlsl_za_zzw_zm1__4">​</a>

For the “Four ZA double-vectors” variant: is the name of the first scalable vector register of the second source multi-vector group, encoded as “Zm” times 4.

<!-- -->

\<Zm2\>  
<a href="" id="isa_bfmlsl_za_zzw_zm2__2">​</a>

Is the name of the second scalable vector register of the second source multi-vector group, encoded as “Zm” times 2 plus 1.

<!-- -->

\<Zn4\>  
<a href="" id="isa_bfmlsl_za_zzw_zn4__2">​</a>

Is the name of the fourth scalable vector register of the first source multi-vector group, encoded as “Zn” times 4 plus 3.

<!-- -->

\<Zm4\>  
<a href="" id="isa_bfmlsl_za_zzw_zm4__2">​</a>

Is the name of the fourth scalable vector register of the second source multi-vector group, encoded as “Zm” times 4 plus 3.

###### Operation

<div>

    CheckStreamingSVEAndZAEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV esize;
    let vectors : integer = VL DIV 8;
    let vstride : integer = vectors DIV nreg;
    let vbase : bits(32) = X{32}(v);
    var vec : integer = (UInt(vbase) + offset) MOD vstride;
    var result : bits(VL);
    vec = vec - vec MOD 2;
    for r = 0 to nreg-1 do
        let op1 : bits(VL) = Z{VL}(n+r);
        let op2 : bits(VL) = Z{VL}(m+r);
        for i = 0 to 1 do
            let op3 : bits(VL) = ZAvector{VL}(vec + i);
            for e = 0 to elements-1 do
                var elem1 : bits(hsize) = GetElem{hsize, VL}(op1, 2 * e + i);
                elem1 = BFNeg(elem1);
                let elem2 : bits(hsize) = GetElem{hsize, VL}(op2, 2 * e + i);
                let elem3 : bits(esize) = GetElem{esize, VL}(op3, e);
                let sum : bits(esize) = BFMulAddH_ZA(elem3, elem1, elem2, FPCR());
                result = SetElem{VL, esize}(result, e, sum);
            end;
            ZAvector{VL}(vec + i) = result;
        end;
        vec = vec + vstride;
    end;

</div>
