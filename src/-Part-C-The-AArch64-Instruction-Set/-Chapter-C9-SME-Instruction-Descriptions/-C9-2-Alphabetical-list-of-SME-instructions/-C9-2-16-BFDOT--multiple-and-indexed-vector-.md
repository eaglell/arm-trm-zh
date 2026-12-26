##### ​C9.2.16
BFDOT (multiple and indexed vector)

##### C9.2.16 BFDOT (multiple and indexed vector)

Multi-vector BFloat16 dot product by indexed element to single-precision

This instruction does the following:

- If FEAT_EBF16 is not implemented or FPCR.EBF is 0, it performs an unfused sum-of-products of each pair of adjacent BFloat16 elements in the 32-bit elements of the two or four first source vectors with the pair of BFloat16 elements in the indexed 32-bit element from the corresponding 128-bit segment of the second source vector. The single-precision products are rounded before they are summed to generate the sum-of-products, and the sum-of-products is rounded before accumulation into the corresponding single-precision destination ZA element.

- If FEAT_EBF16 is implemented and FPCR.EBF is 1, it performs a fused sum-of-products of each pair of adjacent BFloat16 elements in the 32-bit elements of the two or four first source vectors with the pair of BFloat16 elements in the indexed 32-bit element from the corresponding 128-bit segment of the second source vector. The sum-of-products is rounded before accumulation into the corresponding single-precision destination ZA element.

The BFloat16 pairs within the second source vector are specified using an immediate index that selects the same BFloat16 pair position within each 128-bit vector segment.

The single-vector group within each half of or each quarter of the ZA array is selected by the sum of the vector select register and offset, modulo half or quarter the number of ZA array vectors.

The `vector group` symbol, `VGx2` or `VGx4`, indicates that the ZA operand consists of two or four ZA single-vector groups respectively. The vector group symbol is preferred for disassembly, but optional in assembler source code.

This instruction follows SME2 ZA-targeting BFloat16 numerical behaviors.

This instruction is unpredicated.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-16-BFDOT--multiple-and-indexed-vector-?lang=en#isa_bfdot_za_zzi_iclass_two_za_single_vectors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-16-BFDOT--multiple-and-indexed-vector-?lang=en#isa_bfdot_za_zzi_iclass_two_za_single_vectors">Two ZA single-vectors</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-16-BFDOT--multiple-and-indexed-vector-?lang=en#isa_bfdot_za_zzi_iclass_four_za_single_vectors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-16-BFDOT--multiple-and-indexed-vector-?lang=en#isa_bfdot_za_zzi_iclass_four_za_single_vectors">Four ZA single-vectors</a>

###### Two ZA single-vectors

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a3c7?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a3c7" />

</div>

###### Encoding

<div>

    BFDOT  ZA.S[<Wv>, <offs>{, VGx2}], { <Zn1>.H-<Zn2>.H }, <Zm>.H[<index>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
    let v : integer = UInt(‘010’::Rv);
    let n : integer = UInt(Zn::‘0’);
    let m : integer = UInt(‘0’::Zm);
    let offset : integer = UInt(o3);
    let index : integer{} = UInt(i2);
    let nreg : integer{} = 2;
    let esize : integer{} = 32;
    let hsize : integer{} = esize DIV 2;

</div>

###### Four ZA single-vectors

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a5ef?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a5ef" />

</div>

###### Encoding

<div>

    BFDOT  ZA.S[<Wv>, <offs>{, VGx4}], { <Zn1>.H-<Zn4>.H }, <Zm>.H[<index>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
    let v : integer = UInt(‘010’::Rv);
    let n : integer = UInt(Zn::‘00’);
    let m : integer = UInt(‘0’::Zm);
    let offset : integer = UInt(o3);
    let index : integer{} = UInt(i2);
    let nreg : integer{} = 4;
    let esize : integer{} = 32;
    let hsize : integer{} = esize DIV 2;

</div>

###### Assembler Symbols

\<Wv\>  
<a href="" id="isa_bfdot_za_zzi_wv">​</a>

Is the 32-bit name of the vector select register W8-W11, encoded as “Rv” plus 8.

<!-- -->

\<offs\>  
<a href="" id="isa_bfdot_za_zzi_offs">​</a>

Is the vector select offset, in the range 0 to 7, encoded in the “o3” field.

<!-- -->

\<Zn1\>  
<a href="" id="isa_bfdot_za_zzi_zn1__2">​</a>

For the “Two ZA single-vectors” variant: is the name of the first scalable vector register of the first source multi-vector group, encoded as “Zn” times 2.

<a href="" id="isa_bfdot_za_zzi_zn1__3">​</a>

For the “Four ZA single-vectors” variant: is the name of the first scalable vector register of the first source multi-vector group, encoded as “Zn” times 4.

<!-- -->

\<Zn2\>  
<a href="" id="isa_bfdot_za_zzi_zn2__2">​</a>

Is the name of the second scalable vector register of the first source multi-vector group, encoded as “Zn” times 2 plus 1.

<!-- -->

\<Zm\>  
<a href="" id="isa_bfdot_za_zzi_zm__2">​</a>

Is the name of the second source scalable vector register Z0-Z15, encoded in the “Zm” field.

<!-- -->

\<index\>  
<a href="" id="isa_bfdot_za_zzi_index__17">​</a>

Is the immediate index of a pair of 16-bit elements within each 128-bit vector segment, in the range 0 to 3, encoded in the “i2” field.

<!-- -->

\<Zn4\>  
<a href="" id="isa_bfdot_za_zzi_zn4__2">​</a>

Is the name of the fourth scalable vector register of the first source multi-vector group, encoded as “Zn” times 4 plus 3.

###### Operation

<div>

    CheckStreamingSVEAndZAEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV esize;
    let vectors : integer = VL DIV 8;
    let vstride : integer = vectors DIV nreg;
    let segmentsize : integer{} = 128;
    let eltspersegment : integer{} = segmentsize DIV esize;
    let vbase : bits(32) = X{32}(v);
    var vec : integer = (UInt(vbase) + offset) MOD vstride;
    var result : bits(VL);
    for r = 0 to nreg-1 do
        let operand1 : bits(VL) = Z{VL}(n+r);
        let operand2 : bits(VL) = Z{VL}(m);
        let operand3 : bits(VL) = ZAvector{VL}(vec);
        for e = 0 to elements-1 do
            let elt1_a : bits(hsize) = GetElem{hsize, VL}(operand1, 2 * e + 0);
            let elt1_b : bits(hsize) = GetElem{hsize, VL}(operand1, 2 * e + 1);
            let segmentbase : integer{} = e - e MOD eltspersegment;
            let s : integer{} = segmentbase + index;
            let elt2_a : bits(hsize) = GetElem{hsize, VL}(operand2, 2 * s + 0);
            let elt2_b : bits(hsize) = GetElem{hsize, VL}(operand2, 2 * s + 1);
            var sum : bits(esize) = GetElem{esize, VL}(operand3, e);
            sum = BFDotAdd(sum, elt1_a, elt1_b, elt2_a, elt2_b, FPCR());
            result = SetElem{VL, esize}(result, e, sum);
        end;
        ZAvector{VL}(vec) = result;
        vec = vec + vstride;
    end;

</div>
