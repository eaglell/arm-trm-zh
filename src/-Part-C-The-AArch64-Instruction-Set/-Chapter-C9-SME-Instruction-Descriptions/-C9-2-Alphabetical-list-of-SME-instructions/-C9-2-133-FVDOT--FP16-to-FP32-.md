##### ​C9.2.133
FVDOT (FP16 to FP32)

##### C9.2.133 FVDOT (FP16 to FP32)

Multi-vector half-precision vertical dot product by indexed element to single-precision

This instruction calculates the fused sum-of-products of a vertical pair of half-precision values in the corresponding elements of the two first source vectors with a horizontal pair of half-precision values in the indexed 32-bit element from the corresponding 128-bit segment of the second source vector. The sum-of-products is rounded before being added to the corresponding single-precision destination ZA element.

The half-precision pairs within the second source vector are specified using an immediate index that selects the same pair position within each 128-bit vector segment.

The single-vector group within each half of the ZA array is selected by the sum of the vector select register and offset, modulo half the number of ZA array vectors.

The `vector group` symbol `VGx2` indicates that the ZA operand consists of two ZA single-vector groups. The vector group symbol is preferred for disassembly, but optional in assembler source code.

This instruction follows SME ZA-targeting floating-point behaviors.

This instruction is unpredicated.

###### SME2

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89cff?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89cff" />

</div>

###### Encoding

<div>

    FVDOT  ZA.S[<Wv>, <offs>{, VGx2}], { <Zn1>.H-<Zn2>.H }, <Zm>.H[<index>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
    let v : integer = UInt(‘010’::Rv);
    let n : integer = UInt(Zn::‘0’);
    let m : integer = UInt(‘0’::Zm);
    let offset : integer = UInt(o3);
    let index : integer{} = UInt(i2);
    let esize : integer{} = 32;
    let hsize : integer{} = esize DIV 2;

</div>

###### Assembler Symbols

\<Wv\>  
<a href="" id="isa_fvdot_za_zzi_wv">​</a>

Is the 32-bit name of the vector select register W8-W11, encoded as “Rv” plus 8.

<!-- -->

\<offs\>  
<a href="" id="isa_fvdot_za_zzi_offs">​</a>

Is the vector select offset, in the range 0 to 7, encoded in the “o3” field.

<!-- -->

\<Zn1\>  
<a href="" id="isa_fvdot_za_zzi_zn1__2">​</a>

Is the name of the first scalable vector register of the first source multi-vector group, encoded as “Zn” times 2.

<!-- -->

\<Zn2\>  
<a href="" id="isa_fvdot_za_zzi_zn2__2">​</a>

Is the name of the second scalable vector register of the first source multi-vector group, encoded as “Zn” times 2 plus 1.

<!-- -->

\<Zm\>  
<a href="" id="isa_fvdot_za_zzi_zm__2">​</a>

Is the name of the second source scalable vector register Z0-Z15, encoded in the “Zm” field.

<!-- -->

\<index\>  
<a href="" id="isa_fvdot_za_zzi_index__17">​</a>

Is the immediate index of a pair of 16-bit elements within each 128-bit vector segment, in the range 0 to 3, encoded in the “i2” field.

###### Operation

<div>

    CheckStreamingSVEAndZAEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV esize;
    let vectors : integer = VL DIV 8;
    let vstride : integer = vectors DIV 2;
    let segmentsize : integer{} = 128;
    let eltspersegment : integer{} = segmentsize DIV esize;
    let vbase : bits(32) = X{32}(v);
    var vec : integer = (UInt(vbase) + offset) MOD vstride;
    var result : bits(VL);
    for r = 0 to 1 do
        let operand1a : bits(VL) = Z{VL}(n);
        let operand1b : bits(VL) = Z{VL}(n+1);
        let operand2 : bits(VL) = Z{VL}(m);
        let operand3 : bits(VL) = ZAvector{VL}(vec);
        for e = 0 to elements-1 do
            let segmentbase : integer{} = e - e MOD eltspersegment;
            let s : integer{} = segmentbase + index;
            let elt1_a : bits(hsize) = GetElem{hsize, VL}(operand1a, 2 * e + r);
            let elt1_b : bits(hsize) = GetElem{hsize, VL}(operand1b, 2 * e + r);
            let elt2_a : bits(hsize) = GetElem{hsize, VL}(operand2, 2 * s + 0);
            let elt2_b : bits(hsize) = GetElem{hsize, VL}(operand2, 2 * s + 1);
            var sum : bits(esize) = GetElem{esize, VL}(operand3, e);
            sum = FPDotAdd_ZA(sum, elt1_a, elt1_b, elt2_a, elt2_b, FPCR());
            result = SetElem{VL, esize}(result, e, sum);
        end;
        ZAvector{VL}(vec) = result;
        vec = vec + vstride;
    end;

</div>
