##### ​C9.2.36
BFMLSL (multiple and indexed vector)

##### C9.2.36 BFMLSL (multiple and indexed vector)

Multi-vector BFloat16 multiply-subtract by indexed element from single-precision

This instruction widens the BFloat16 elements of the one, two, or four first source vectors, and the indexed BFloat16 element from the corresponding 128-bit segment of the second source vector, to single-precision format and multiplies them. The products are subtracted without intermediate rounding from the corresponding single-precision destination ZA elements.

The BFloat16 elements within the second source vector are specified using a 3-bit immediate index that selects the same element position within each 128-bit vector segment.

The double-vector group within all of, each half of, or each quarter of the ZA array is selected by the sum of the vector select register and offset range, modulo all, half, or quarter the number of ZA array vectors.

The `vector group` symbol, `VGx2` or `VGx4`, indicates that the ZA operand consists of two or four ZA double-vector groups respectively. The vector group symbol is preferred for disassembly, but optional in assembler source code.

This instruction follows SME ZA-targeting floating-point behaviors.

This instruction is unpredicated.

It has encodings from 3 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-36-BFMLSL--multiple-and-indexed-vector-?lang=en#isa_bfmlsl_za_zzi_iclass_one_za_double_vector" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-36-BFMLSL--multiple-and-indexed-vector-?lang=en#isa_bfmlsl_za_zzi_iclass_one_za_double_vector">One ZA double-vector</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-36-BFMLSL--multiple-and-indexed-vector-?lang=en#isa_bfmlsl_za_zzi_iclass_two_za_double_vectors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-36-BFMLSL--multiple-and-indexed-vector-?lang=en#isa_bfmlsl_za_zzi_iclass_two_za_double_vectors">Two ZA double-vectors</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-36-BFMLSL--multiple-and-indexed-vector-?lang=en#isa_bfmlsl_za_zzi_iclass_four_za_double_vectors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-36-BFMLSL--multiple-and-indexed-vector-?lang=en#isa_bfmlsl_za_zzi_iclass_four_za_double_vectors">Four ZA double-vectors</a>

###### One ZA double-vector

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89a19?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89a19" />

</div>

###### Encoding

<div>

    BFMLSL  ZA.S[<Wv>, <offs1>:<offs2>], <Zn>.H, <Zm>.H[<index>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
    let v : integer = UInt(‘010’::Rv);
    let n : integer = UInt(Zn);
    let m : integer = UInt(‘0’::Zm);
    let offset : integer = UInt(o3::‘0’);
    let index : integer{} = UInt(i3h::i3l);
    let nreg : integer{} = 1;
    let esize : integer{} = 32;
    let hsize : integer{} = esize DIV 2;

</div>

###### Two ZA double-vectors

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a2f6?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a2f6" />

</div>

###### Encoding

<div>

    BFMLSL  ZA.S[<Wv>, <offs1>:<offs2>{, VGx2}], { <Zn1>.H-<Zn2>.H }, <Zm>.H[<index>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
    let v : integer = UInt(‘010’::Rv);
    let n : integer = UInt(Zn::‘0’);
    let m : integer = UInt(‘0’::Zm);
    let offset : integer = UInt(o2::‘0’);
    let index : integer{} = UInt(i3h::i3l);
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

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89fd5?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89fd5" />

</div>

###### Encoding

<div>

    BFMLSL  ZA.S[<Wv>, <offs1>:<offs2>{, VGx4}], { <Zn1>.H-<Zn4>.H }, <Zm>.H[<index>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
    let v : integer = UInt(‘010’::Rv);
    let n : integer = UInt(Zn::‘00’);
    let m : integer = UInt(‘0’::Zm);
    let offset : integer = UInt(o2::‘0’);
    let index : integer{} = UInt(i3h::i3l);
    let nreg : integer{} = 4;
    let esize : integer{} = 32;
    let hsize : integer{} = esize DIV 2;

</div>

###### Assembler Symbols

\<Wv\>  
<a href="" id="isa_bfmlsl_za_zzi_wv">​</a>

Is the 32-bit name of the vector select register W8-W11, encoded as “Rv” plus 8.

<!-- -->

\<offs1\>  
<a href="" id="isa_bfmlsl_za_zzi_offs1">​</a>

For the “One ZA double-vector” variant: is the first vector select offset, encoded as “o3” times 2.

<a href="" id="isa_bfmlsl_za_zzi_offs1__2">​</a>

For the “Four ZA double-vectors” and “Two ZA double-vectors” variants: is the first vector select offset, encoded as “o2” times 2.

<!-- -->

\<offs2\>  
<a href="" id="isa_bfmlsl_za_zzi_offs2">​</a>

For the “One ZA double-vector” variant: is the second vector select offset, encoded as “o3” times 2 plus 1.

<a href="" id="isa_bfmlsl_za_zzi_offs2__2">​</a>

For the “Four ZA double-vectors” and “Two ZA double-vectors” variants: is the second vector select offset, encoded as “o2” times 2 plus 1.

<!-- -->

\<Zn\>  
<a href="" id="isa_bfmlsl_za_zzi_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_bfmlsl_za_zzi_zm__2">​</a>

Is the name of the second source scalable vector register Z0-Z15, encoded in the “Zm” field.

<!-- -->

\<index\>  
<a href="" id="isa_bfmlsl_za_zzi_index__18">​</a>

Is the element index, in the range 0 to 7, encoded in the “i3h:i3l” fields.

<!-- -->

\<Zn1\>  
<a href="" id="isa_bfmlsl_za_zzi_zn1__2">​</a>

For the “Two ZA double-vectors” variant: is the name of the first scalable vector register of the first source multi-vector group, encoded as “Zn” times 2.

<a href="" id="isa_bfmlsl_za_zzi_zn1__3">​</a>

For the “Four ZA double-vectors” variant: is the name of the first scalable vector register of the first source multi-vector group, encoded as “Zn” times 4.

<!-- -->

\<Zn2\>  
<a href="" id="isa_bfmlsl_za_zzi_zn2__2">​</a>

Is the name of the second scalable vector register of the first source multi-vector group, encoded as “Zn” times 2 plus 1.

<!-- -->

\<Zn4\>  
<a href="" id="isa_bfmlsl_za_zzi_zn4__2">​</a>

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
    vec = vec - vec MOD 2;
    for r = 0 to nreg-1 do
        let op1 : bits(VL) = Z{VL}(n+r);
        let op2 : bits(VL) = Z{VL}(m);
        for i = 0 to 1 do
            let op3 : bits(VL) = ZAvector{VL}(vec + i);
            for e = 0 to elements-1 do
                var elem1 : bits(hsize) = GetElem{hsize, VL}(op1, 2 * e + i);
                elem1 = BFNeg(elem1);
                let segmentbase : integer{} = e - e MOD eltspersegment;
                let s : integer{} = 2 * segmentbase + index;
                let elem2 : bits(hsize) = GetElem{hsize, VL}(op2, s);
                let elem3 : bits(esize) = GetElem{esize, VL}(op3, e);
                let sum : bits(esize) = BFMulAddH_ZA(elem3, elem1, elem2, FPCR());
                result = SetElem{VL, esize}(result, e, sum);
            end;
            ZAvector{VL}(vec + i) = result;
        end;
        vec = vec + vstride;
    end;

</div>
