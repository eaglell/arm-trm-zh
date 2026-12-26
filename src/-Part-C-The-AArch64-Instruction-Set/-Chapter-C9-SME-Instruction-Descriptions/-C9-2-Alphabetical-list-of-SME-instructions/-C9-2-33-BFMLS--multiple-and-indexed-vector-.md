##### ​C9.2.33
BFMLS (multiple and indexed vector)

##### C9.2.33 BFMLS (multiple and indexed vector)

Multi-vector BFloat16 fused multiply-subtract by indexed element

This instruction multiplies the BFloat16 elements of the two or four first source vectors by the indexed BFloat16 element from the corresponding 128-bit segment of the second source vector. The products are subtracted without intermediate rounding from the corresponding BFloat16 destination ZA elements.

The elements within the second source vector are specified using an immediate element index that selects the same element position within each 128-bit vector segment.

The single-vector group within each half of or each quarter of the ZA array is selected by the sum of the vector select register and offset, modulo half or quarter the number of ZA array vectors.

The `vector group` symbol, `VGx2` or `VGx4`, indicates that the ZA operand consists of two or four ZA single-vector groups respectively. The vector group symbol is preferred for disassembly, but optional in assembler source code.

This instruction follows SME2 ZA-targeting non-widening BFloat16 numerical behaviors.

This instruction is unpredicated.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-33-BFMLS--multiple-and-indexed-vector-?lang=en#isa_bfmls_za_zzi_iclass_two_za_single_vectors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-33-BFMLS--multiple-and-indexed-vector-?lang=en#isa_bfmls_za_zzi_iclass_two_za_single_vectors">Two ZA single-vectors</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-33-BFMLS--multiple-and-indexed-vector-?lang=en#isa_bfmls_za_zzi_iclass_four_za_single_vectors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-33-BFMLS--multiple-and-indexed-vector-?lang=en#isa_bfmls_za_zzi_iclass_four_za_single_vectors">Four ZA single-vectors</a>

###### Two ZA single-vectors

###### (FEAT_SME_B16B16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89e66?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89e66" />

</div>

###### Encoding

<div>

    BFMLS  ZA.H[<Wv>, <offs>{, VGx2}], { <Zn1>.H-<Zn2>.H }, <Zm>.H[<index>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME_B16B16) then EndOfDecode(Decode_UNDEF); end;
    let v : integer = UInt(‘010’::Rv);
    let esize : integer{} = 16;
    let n : integer = UInt(Zn::‘0’);
    let m : integer = UInt(‘0’::Zm);
    let offset : integer = UInt(o3);
    let index : integer = UInt(i3h::i3l);
    let nreg : integer{} = 2;

</div>

###### Four ZA single-vectors

###### (FEAT_SME_B16B16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a1c3?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a1c3" />

</div>

###### Encoding

<div>

    BFMLS  ZA.H[<Wv>, <offs>{, VGx4}], { <Zn1>.H-<Zn4>.H }, <Zm>.H[<index>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME_B16B16) then EndOfDecode(Decode_UNDEF); end;
    let v : integer = UInt(‘010’::Rv);
    let esize : integer{} = 16;
    let n : integer = UInt(Zn::‘00’);
    let m : integer = UInt(‘0’::Zm);
    let offset : integer = UInt(o3);
    let index : integer = UInt(i3h::i3l);
    let nreg : integer{} = 4;

</div>

###### Assembler Symbols

\<Wv\>  
<a href="" id="isa_bfmls_za_zzi_wv">​</a>

Is the 32-bit name of the vector select register W8-W11, encoded as “Rv” plus 8.

<!-- -->

\<offs\>  
<a href="" id="isa_bfmls_za_zzi_offs">​</a>

Is the vector select offset, in the range 0 to 7, encoded in the “o3” field.

<!-- -->

\<Zn1\>  
<a href="" id="isa_bfmls_za_zzi_zn1__2">​</a>

For the “Two ZA single-vectors” variant: is the name of the first scalable vector register of the first source multi-vector group, encoded as “Zn” times 2.

<a href="" id="isa_bfmls_za_zzi_zn1__3">​</a>

For the “Four ZA single-vectors” variant: is the name of the first scalable vector register of the first source multi-vector group, encoded as “Zn” times 4.

<!-- -->

\<Zn2\>  
<a href="" id="isa_bfmls_za_zzi_zn2__2">​</a>

Is the name of the second scalable vector register of the first source multi-vector group, encoded as “Zn” times 2 plus 1.

<!-- -->

\<Zm\>  
<a href="" id="isa_bfmls_za_zzi_zm__2">​</a>

Is the name of the second source scalable vector register Z0-Z15, encoded in the “Zm” field.

<!-- -->

\<index\>  
<a href="" id="isa_bfmls_za_zzi_index__18">​</a>

Is the element index, in the range 0 to 7, encoded in the “i3h:i3l” fields.

<!-- -->

\<Zn4\>  
<a href="" id="isa_bfmls_za_zzi_zn4__2">​</a>

Is the name of the fourth scalable vector register of the first source multi-vector group, encoded as “Zn” times 4 plus 3.

###### Operation

<div>

    CheckStreamingSVEAndZAEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV esize;
    let vectors : integer = VL DIV 8;
    let vstride : integer = vectors DIV nreg;
    let segmentsize : integer{} = 128;
    let eltspersegment : integer = segmentsize DIV esize;
    let vbase : bits(32) = X{32}(v);
    var vec : integer = (UInt(vbase) + offset) MOD vstride;
    var result : bits(VL);
    for r = 0 to nreg-1 do
        let op1 : bits(VL) = Z{VL}(n+r);
        let op2 : bits(VL) = Z{VL}(m);
        let op3 : bits(VL) = ZAvector{VL}(vec);
        for e = 0 to elements-1 do
            var elem1 : bits(esize) = GetElem{esize, VL}(op1, e);
            elem1 = BFNeg(elem1);
            let segmentbase : integer = e - e MOD eltspersegment;
            let s : integer = segmentbase + index;
            let elem2 : bits(esize) = GetElem{esize, VL}(op2, s);
            let elem3 : bits(esize) = GetElem{esize, VL}(op3, e);
            let sum : bits(esize) = BFMulAdd_ZA(elem3, elem1, elem2, FPCR());
            result = SetElem{VL, esize}(result, e, sum);
        end;
        ZAvector{VL}(vec) = result;
        vec = vec + vstride;
    end;

</div>
