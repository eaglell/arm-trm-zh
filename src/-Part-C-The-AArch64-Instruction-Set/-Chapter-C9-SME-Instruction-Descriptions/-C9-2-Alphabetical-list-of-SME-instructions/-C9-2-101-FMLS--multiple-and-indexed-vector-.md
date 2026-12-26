##### ​C9.2.101
FMLS (multiple and indexed vector)

##### C9.2.101 FMLS (multiple and indexed vector)

Multi-vector floating-point fused multiply-subtract by indexed element

This instruction multiplies the floating-point elements of the two or four first source vectors by the indexed floating-point element from the corresponding 128-bit segment of the second source vector. The products are subtracted without intermediate rounding from the corresponding floating-point destination ZA elements.

The elements within the second source vector are specified using an immediate element index that selects the same element position within each 128-bit vector segment.

The single-vector group within each half of or each quarter of the ZA array is selected by the sum of the vector select register and offset, modulo half or quarter the number of ZA array vectors.

The `vector group` symbol, `VGx2` or `VGx4`, indicates that the ZA operand consists of two or four ZA single-vector groups respectively. The vector group symbol is preferred for disassembly, but optional in assembler source code.

This instruction follows SME ZA-targeting floating-point behaviors.

This instruction is unpredicated.

It has encodings from 6 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-101-FMLS--multiple-and-indexed-vector-?lang=en#isa_fmls_za_zzi_iclass_two_za_single_vectors_of_half_precision_elements" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-101-FMLS--multiple-and-indexed-vector-?lang=en#isa_fmls_za_zzi_iclass_two_za_single_vectors_of_half_precision_elements">Two ZA single-vectors of half-precision elements</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-101-FMLS--multiple-and-indexed-vector-?lang=en#isa_fmls_za_zzi_iclass_two_za_single_vectors_of_single_precision_elements" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-101-FMLS--multiple-and-indexed-vector-?lang=en#isa_fmls_za_zzi_iclass_two_za_single_vectors_of_single_precision_elements">Two ZA single-vectors of single-precision elements</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-101-FMLS--multiple-and-indexed-vector-?lang=en#isa_fmls_za_zzi_iclass_two_za_single_vectors_of_double_precision_elements" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-101-FMLS--multiple-and-indexed-vector-?lang=en#isa_fmls_za_zzi_iclass_two_za_single_vectors_of_double_precision_elements">Two ZA single-vectors of double-precision elements</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-101-FMLS--multiple-and-indexed-vector-?lang=en#isa_fmls_za_zzi_iclass_four_za_single_vectors_of_half_precision_elements" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-101-FMLS--multiple-and-indexed-vector-?lang=en#isa_fmls_za_zzi_iclass_four_za_single_vectors_of_half_precision_elements">Four ZA single-vectors of half-precision elements</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-101-FMLS--multiple-and-indexed-vector-?lang=en#isa_fmls_za_zzi_iclass_four_za_single_vectors_of_single_precision_elements" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-101-FMLS--multiple-and-indexed-vector-?lang=en#isa_fmls_za_zzi_iclass_four_za_single_vectors_of_single_precision_elements">Four ZA single-vectors of single-precision elements</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-101-FMLS--multiple-and-indexed-vector-?lang=en#isa_fmls_za_zzi_iclass_four_za_single_vectors_of_double_precision_elements" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-101-FMLS--multiple-and-indexed-vector-?lang=en#isa_fmls_za_zzi_iclass_four_za_single_vectors_of_double_precision_elements">Four ZA single-vectors of double-precision elements</a>

###### Two ZA single-vectors of half-precision elements

###### (FEAT_SME_F16F16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8add7?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8add7" />

</div>

###### Encoding

<div>

    FMLS  ZA.H[<Wv>, <offs>{, VGx2}], { <Zn1>.H-<Zn2>.H }, <Zm>.H[<index>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME_F16F16) then EndOfDecode(Decode_UNDEF); end;
    let v : integer = UInt(‘010’::Rv);
    let esize : integer{} = 16;
    let n : integer = UInt(Zn::‘0’);
    let m : integer = UInt(‘0’::Zm);
    let offset : integer = UInt(o3);
    let index : integer = UInt(i3h::i3l);
    let nreg : integer{} = 2;

</div>

###### Two ZA single-vectors of single-precision elements

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89cf2?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89cf2" />

</div>

###### Encoding

<div>

    FMLS  ZA.S[<Wv>, <offs>{, VGx2}], { <Zn1>.S-<Zn2>.S }, <Zm>.S[<index>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
    let v : integer = UInt(‘010’::Rv);
    let esize : integer{} = 32;
    let n : integer = UInt(Zn::‘0’);
    let m : integer = UInt(‘0’::Zm);
    let offset : integer = UInt(o3);
    let index : integer = UInt(i2);
    let nreg : integer{} = 2;

</div>

###### Two ZA single-vectors of double-precision elements

###### (FEAT_SME2 && FEAT_SME_F64F64)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b057?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b057" />

</div>

###### Encoding

<div>

    FMLS  ZA.D[<Wv>, <offs>{, VGx2}], { <Zn1>.D-<Zn2>.D }, <Zm>.D[<index>]

</div>

###### Decode for this encoding

<div>

    if !(IsFeatureImplemented(FEAT_SME2) && IsFeatureImplemented(FEAT_SME_F64F64)) then
        EndOfDecode(Decode_UNDEF);
    end;
    let v : integer = UInt(‘010’::Rv);
    let esize : integer{} = 64;
    let n : integer = UInt(Zn::‘0’);
    let m : integer = UInt(‘0’::Zm);
    let offset : integer = UInt(o3);
    let index : integer = UInt(i1);
    let nreg : integer{} = 2;

</div>

###### Four ZA single-vectors of half-precision elements

###### (FEAT_SME_F16F16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89db6?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89db6" />

</div>

###### Encoding

<div>

    FMLS  ZA.H[<Wv>, <offs>{, VGx4}], { <Zn1>.H-<Zn4>.H }, <Zm>.H[<index>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME_F16F16) then EndOfDecode(Decode_UNDEF); end;
    let v : integer = UInt(‘010’::Rv);
    let esize : integer{} = 16;
    let n : integer = UInt(Zn::‘00’);
    let m : integer = UInt(‘0’::Zm);
    let offset : integer = UInt(o3);
    let index : integer = UInt(i3h::i3l);
    let nreg : integer{} = 4;

</div>

###### Four ZA single-vectors of single-precision elements

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a165?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a165" />

</div>

###### Encoding

<div>

    FMLS  ZA.S[<Wv>, <offs>{, VGx4}], { <Zn1>.S-<Zn4>.S }, <Zm>.S[<index>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
    let v : integer = UInt(‘010’::Rv);
    let esize : integer{} = 32;
    let n : integer = UInt(Zn::‘00’);
    let m : integer = UInt(‘0’::Zm);
    let offset : integer = UInt(o3);
    let index : integer = UInt(i2);
    let nreg : integer{} = 4;

</div>

###### Four ZA single-vectors of double-precision elements

###### (FEAT_SME2 && FEAT_SME_F64F64)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a322?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a322" />

</div>

###### Encoding

<div>

    FMLS  ZA.D[<Wv>, <offs>{, VGx4}], { <Zn1>.D-<Zn4>.D }, <Zm>.D[<index>]

</div>

###### Decode for this encoding

<div>

    if !(IsFeatureImplemented(FEAT_SME2) && IsFeatureImplemented(FEAT_SME_F64F64)) then
        EndOfDecode(Decode_UNDEF);
    end;
    let v : integer = UInt(‘010’::Rv);
    let esize : integer{} = 64;
    let n : integer = UInt(Zn::‘00’);
    let m : integer = UInt(‘0’::Zm);
    let offset : integer = UInt(o3);
    let index : integer = UInt(i1);
    let nreg : integer{} = 4;

</div>

###### Assembler Symbols

\<Wv\>  
<a href="" id="isa_fmls_za_zzi_wv">​</a>

Is the 32-bit name of the vector select register W8-W11, encoded as “Rv” plus 8.

<!-- -->

\<offs\>  
<a href="" id="isa_fmls_za_zzi_offs">​</a>

Is the vector select offset, in the range 0 to 7, encoded in the “o3” field.

<!-- -->

\<Zn1\>  
<a href="" id="isa_fmls_za_zzi_zn1__2">​</a>

For the “Two ZA single-vectors of double-precision elements”, “Two ZA single-vectors of half-precision elements”, and “Two ZA single-vectors of single-precision elements” variants: is the name of the first scalable vector register of the first source multi-vector group, encoded as “Zn” times 2.

<a href="" id="isa_fmls_za_zzi_zn1__3">​</a>

For the “Four ZA single-vectors of double-precision elements”, “Four ZA single-vectors of half-precision elements”, and “Four ZA single-vectors of single-precision elements” variants: is the name of the first scalable vector register of the first source multi-vector group, encoded as “Zn” times 4.

<!-- -->

\<Zn2\>  
<a href="" id="isa_fmls_za_zzi_zn2__2">​</a>

Is the name of the second scalable vector register of the first source multi-vector group, encoded as “Zn” times 2 plus 1.

<!-- -->

\<Zm\>  
<a href="" id="isa_fmls_za_zzi_zm__2">​</a>

Is the name of the second source scalable vector register Z0-Z15, encoded in the “Zm” field.

<!-- -->

\<index\>  
<a href="" id="isa_fmls_za_zzi_index__18">​</a>

For the “Four ZA single-vectors of half-precision elements” and “Two ZA single-vectors of half-precision elements” variants: is the element index, in the range 0 to 7, encoded in the “i3h:i3l” fields.

<a href="" id="isa_fmls_za_zzi_index__22">​</a>

For the “Four ZA single-vectors of single-precision elements” and “Two ZA single-vectors of single-precision elements” variants: is the element index, in the range 0 to 3, encoded in the “i2” field.

<a href="" id="isa_fmls_za_zzi_index__21">​</a>

For the “Four ZA single-vectors of double-precision elements” and “Two ZA single-vectors of double-precision elements” variants: is the element index, in the range 0 to 1, encoded in the “i1” field.

<!-- -->

\<Zn4\>  
<a href="" id="isa_fmls_za_zzi_zn4__2">​</a>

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
            elem1 = FPNeg{esize}(elem1, FPCR());
            let segmentbase : integer = e - e MOD eltspersegment;
            let s : integer = segmentbase + index;
            let elem2 : bits(esize) = GetElem{esize, VL}(op2, s);
            let elem3 : bits(esize) = GetElem{esize, VL}(op3, e);
            let sum : bits(esize) = FPMulAdd_ZA{esize}(elem3, elem1, elem2, FPCR());
            result = SetElem{VL, esize}(result, e, sum);
        end;
        ZAvector{VL}(vec) = result;
        vec = vec + vstride;
    end;

</div>
