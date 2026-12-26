##### ​C9.2.35
BFMLS (multiple vectors)

##### C9.2.35 BFMLS (multiple vectors)

Multi-vector BFloat16 fused multiply-subtract

This instruction multiplies the BFloat16 elements of the two or four first and second source vectors. The products are subtracted without intermediate rounding from the corresponding BFloat16 destination ZA elements.

The single-vector group within each half of or each quarter of the ZA array is selected by the sum of the vector select register and offset, modulo half or quarter the number of ZA array vectors.

The `vector group` symbol, `VGx2` or `VGx4`, indicates that the ZA operand consists of two or four ZA single-vector groups respectively. The vector group symbol is preferred for disassembly, but optional in assembler source code.

This instruction follows SME2 ZA-targeting non-widening BFloat16 numerical behaviors.

This instruction is unpredicated.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-35-BFMLS--multiple-vectors-?lang=en#isa_bfmls_za_zzw_iclass_two_za_single_vectors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-35-BFMLS--multiple-vectors-?lang=en#isa_bfmls_za_zzw_iclass_two_za_single_vectors">Two ZA single-vectors</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-35-BFMLS--multiple-vectors-?lang=en#isa_bfmls_za_zzw_iclass_four_za_single_vectors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-35-BFMLS--multiple-vectors-?lang=en#isa_bfmls_za_zzw_iclass_four_za_single_vectors">Four ZA single-vectors</a>

###### Two ZA single-vectors

###### (FEAT_SME_B16B16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a27e?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a27e" />

</div>

###### Encoding

<div>

    BFMLS  ZA.H[<Wv>, <offs>{, VGx2}], { <Zn1>.H-<Zn2>.H }, { <Zm1>.H-<Zm2>.H }

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME_B16B16) then EndOfDecode(Decode_UNDEF); end;
    let v : integer = UInt(‘010’::Rv);
    let esize : integer{} = 16;
    let n : integer = UInt(Zn::‘0’);
    let m : integer = UInt(Zm::‘0’);
    let offset : integer = UInt(o3);
    let nreg : integer{} = 2;

</div>

###### Four ZA single-vectors

###### (FEAT_SME_B16B16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a581?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a581" />

</div>

###### Encoding

<div>

    BFMLS  ZA.H[<Wv>, <offs>{, VGx4}], { <Zn1>.H-<Zn4>.H }, { <Zm1>.H-<Zm4>.H }

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME_B16B16) then EndOfDecode(Decode_UNDEF); end;
    let v : integer = UInt(‘010’::Rv);
    let esize : integer{} = 16;
    let n : integer = UInt(Zn::‘00’);
    let m : integer = UInt(Zm::‘00’);
    let offset : integer = UInt(o3);
    let nreg : integer{} = 4;

</div>

###### Assembler Symbols

\<Wv\>  
<a href="" id="isa_bfmls_za_zzw_wv">​</a>

Is the 32-bit name of the vector select register W8-W11, encoded as “Rv” plus 8.

<!-- -->

\<offs\>  
<a href="" id="isa_bfmls_za_zzw_offs">​</a>

Is the vector select offset, in the range 0 to 7, encoded in the “o3” field.

<!-- -->

\<Zn1\>  
<a href="" id="isa_bfmls_za_zzw_zn1__2">​</a>

For the “Two ZA single-vectors” variant: is the name of the first scalable vector register of the first source multi-vector group, encoded as “Zn” times 2.

<a href="" id="isa_bfmls_za_zzw_zn1__3">​</a>

For the “Four ZA single-vectors” variant: is the name of the first scalable vector register of the first source multi-vector group, encoded as “Zn” times 4.

<!-- -->

\<Zn2\>  
<a href="" id="isa_bfmls_za_zzw_zn2__2">​</a>

Is the name of the second scalable vector register of the first source multi-vector group, encoded as “Zn” times 2 plus 1.

<!-- -->

\<Zm1\>  
<a href="" id="isa_bfmls_za_zzw_zm1__3">​</a>

For the “Two ZA single-vectors” variant: is the name of the first scalable vector register of the second source multi-vector group, encoded as “Zm” times 2.

<a href="" id="isa_bfmls_za_zzw_zm1__4">​</a>

For the “Four ZA single-vectors” variant: is the name of the first scalable vector register of the second source multi-vector group, encoded as “Zm” times 4.

<!-- -->

\<Zm2\>  
<a href="" id="isa_bfmls_za_zzw_zm2__2">​</a>

Is the name of the second scalable vector register of the second source multi-vector group, encoded as “Zm” times 2 plus 1.

<!-- -->

\<Zn4\>  
<a href="" id="isa_bfmls_za_zzw_zn4__2">​</a>

Is the name of the fourth scalable vector register of the first source multi-vector group, encoded as “Zn” times 4 plus 3.

<!-- -->

\<Zm4\>  
<a href="" id="isa_bfmls_za_zzw_zm4__2">​</a>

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
    for r = 0 to nreg-1 do
        let op1 : bits(VL) = Z{VL}(n+r);
        let op2 : bits(VL) = Z{VL}(m+r);
        let op3 : bits(VL) = ZAvector{VL}(vec);
        for e = 0 to elements-1 do
            var elem1 : bits(esize) = GetElem{esize, VL}(op1, e);
            elem1 = BFNeg(elem1);
            let elem2 : bits(esize) = GetElem{esize, VL}(op2, e);
            let elem3 : bits(esize) = GetElem{esize, VL}(op3, e);
            let sum : bits(esize) = BFMulAdd_ZA(elem3, elem1, elem2, FPCR());
            result = SetElem{VL, esize}(result, e, sum);
        end;
        ZAvector{VL}(vec) = result;
        vec = vec + vstride;
    end;

</div>
