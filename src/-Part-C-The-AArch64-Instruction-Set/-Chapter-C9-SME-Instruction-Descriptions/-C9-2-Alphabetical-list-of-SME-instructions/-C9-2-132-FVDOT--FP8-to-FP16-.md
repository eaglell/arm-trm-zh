##### ​C9.2.132
FVDOT (FP8 to FP16)

##### C9.2.132 FVDOT (FP8 to FP16)

Multi-vector 8-bit floating-point vertical dot product by indexed element to half-precision

This instruction calculates the fused sum-of-products of a vertical pair of 8-bit floating-point values in the corresponding elements of the two first source vectors with a horizontal pair of 8-bit floating-point values in the indexed 16-bit element from the corresponding 128-bit segment of the second source vector. The unrounded sum-of-products is scaled by 2<sup>-UInt(FPMR.LSCALE\[3:0\])</sup>, before being added without intermediate rounding to the corresponding half-precision destination ZA element. The 8-bit floating-point encoding format for the elements of the first source vector and the second source vector is selected by `FPMR.F8S1` and `FPMR.F8S2` respectively.

The 8-bit floating-point pairs within the second source vector are specified using an immediate index that selects the same pair position within each 128-bit vector segment.

The single-vector group within each half of the ZA array is selected by the sum of the vector select register and offset, modulo half the number of ZA array vectors.

The `vector group` symbol `VGx2` indicates that the ZA operand consists of two ZA single-vector groups. The vector group symbol is preferred for disassembly, but optional in assembler source code.

This instruction is unpredicated.

###### SME2

###### (FEAT_SME_F8F16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed898f5?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed898f5" />

</div>

###### Encoding

<div>

    FVDOT  ZA.H[<Wv>, <offs>{, VGx2}], { <Zn1>.B-<Zn2>.B }, <Zm>.B[<index>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME_F8F16) then EndOfDecode(Decode_UNDEF); end;
    let v : integer = UInt(‘010’::Rv);
    let n : integer = UInt(Zn::‘0’);
    let m : integer = UInt(‘0’::Zm);
    let offset : integer = UInt(o3);
    let index : integer = UInt(i3h::i3l);
    let esize : integer{} = 16;

</div>

###### Assembler Symbols

\<Wv\>  
<a href="" id="isa_fvdot_za_z8z8i_wv">​</a>

Is the 32-bit name of the vector select register W8-W11, encoded as “Rv” plus 8.

<!-- -->

\<offs\>  
<a href="" id="isa_fvdot_za_z8z8i_offs">​</a>

Is the vector select offset, in the range 0 to 7, encoded in the “o3” field.

<!-- -->

\<Zn1\>  
<a href="" id="isa_fvdot_za_z8z8i_zn1__2">​</a>

Is the name of the first scalable vector register of the first source multi-vector group, encoded as “Zn” times 2.

<!-- -->

\<Zn2\>  
<a href="" id="isa_fvdot_za_z8z8i_zn2__2">​</a>

Is the name of the second scalable vector register of the first source multi-vector group, encoded as “Zn” times 2 plus 1.

<!-- -->

\<Zm\>  
<a href="" id="isa_fvdot_za_z8z8i_zm__2">​</a>

Is the name of the second source scalable vector register Z0-Z15, encoded in the “Zm” field.

<!-- -->

\<index\>  
<a href="" id="isa_fvdot_za_z8z8i_index__20">​</a>

Is the immediate index of a pair of 8-bit elements within each 128-bit vector segment, in the range 0 to 7, encoded in the “i3h:i3l” fields.

###### Operation

<div>

    CheckFPMREnabled();
    CheckStreamingSVEAndZAEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV esize;
    let vectors : integer = VL DIV 8;
    let vstride : integer = vectors DIV 2;
    let eltspersegment : integer = 128 DIV esize;
    let vbase : bits(32) = X{32}(v);
    var vec : integer = (UInt(vbase) + offset) MOD vstride;
    var result : bits(VL);
    for r = 0 to 1 do
        let operand1a : bits(VL) = Z{VL}(n+0);
        let operand1b : bits(VL) = Z{VL}(n+1);
        let operand2 : bits(VL) = Z{VL}(m);
        let operand3 : bits(VL) = ZAvector{VL}(vec);
        for e = 0 to elements-1 do
            var op1 : bits(16);
            op1[0+:8] = GetElem{8, VL}(operand1a, 2 * e + r);
            op1[8+:8] = GetElem{8, VL}(operand1b, 2 * e + r);
            let segmentbase : integer = e - e MOD eltspersegment;
            let s : integer = segmentbase + index;
            let op2 : bits(16) = operand2[(s * 16) +: 16];
            var sum : bits(esize) = GetElem{esize, VL}(operand3, e);
            sum = FP8DotAddFP{16, 16}(sum, op1, op2, FPCR(), FPMR());
            result = SetElem{VL, esize}(result, e, sum);
        end;
        ZAvector{VL}(vec) = result;
        vec = vec + vstride;
    end;

</div>
