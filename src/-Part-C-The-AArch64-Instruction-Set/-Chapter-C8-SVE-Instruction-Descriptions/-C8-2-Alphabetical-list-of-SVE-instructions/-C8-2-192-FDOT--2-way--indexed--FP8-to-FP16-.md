##### ​C8.2.192
FDOT (2-way, indexed, FP8 to FP16)

##### C8.2.192 FDOT (2-way, indexed, FP8 to FP16)

8-bit floating-point dot product by indexed element to half-precision

This instruction calculates the fused sum-of-products of a pair of 8-bit floating-point values in the 16-bit elements of the first source vector and a pair of 8-bit floating-point values in the indexed 16-bit element from the corresponding 128-bit segment of the second source vector. The unrounded sum-of-products is scaled by 2<sup>-UInt(FPMR.LSCALE\[3:0\])</sup>, before being added without intermediate rounding to the corresponding half-precision element of the destination vector.

The 8-bit floating-point pairs within the second source vector are specified using an immediate index that selects the same pair position within each 128-bit vector segment. The 8-bit floating-point encoding format for the elements of the first source vector and the second source vector is selected by `FPMR.F8S1` and `FPMR.F8S2` respectively.

This instruction is unpredicated.

###### SVE2

###### ((FEAT_SVE2 && FEAT_FP8DOT2) \|\| FEAT_SSVE_FP8DOT2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89fed?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89fed" />

</div>

###### Encoding

<div>

    FDOT  <Zda>.H, <Zn>.B, <Zm>.B[<imm>]

</div>

###### Decode for this encoding

<div>

    if !HaveSVE2FP8DOT2() then EndOfDecode(Decode_UNDEF); end;
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(Zda);
    let esize : integer{} = 16;
    let index : integer = UInt(i3h::i3l);

</div>

###### Assembler Symbols

\<Zda\>  
<a href="" id="isa_fdot_z_zz8z8i_zda">​</a>

Is the name of the third source and destination scalable vector register, encoded in the “Zda” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_fdot_z_zz8z8i_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_fdot_z_zz8z8i_zm__4">​</a>

Is the name of the second source scalable vector register Z0-Z7, encoded in the “Zm” field.

<!-- -->

\<imm\>  
<a href="" id="isa_fdot_z_zz8z8i_imm__53">​</a>

Is the immediate index of a pair of 8-bit elements within each 128-bit vector segment, in the range 0 to 7, encoded in the “i3h:i3l” fields.

###### Operation

<div>

    CheckFPMREnabled();
    if IsFeatureImplemented(FEAT_SSVE_FP8DOT2) && IsFeatureImplemented(FEAT_FP8DOT2) then
        CheckSVEEnabled();
    elsif IsFeatureImplemented(FEAT_FP8DOT2) then
        CheckNonStreamingSVEEnabled();
    else
        CheckStreamingSVEEnabled();
    end;
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV esize;
    let eltspersegment : integer = 128 DIV esize;
    let operand1 : bits(VL) = Z{VL}(n);
    let operand2 : bits(VL) = Z{VL}(m);
    let operand3 : bits(VL) = Z{VL}(da);
    var result : bits(VL);
    for e = 0 to elements-1 do
        let segmentbase : integer = e - e MOD eltspersegment;
        let s : integer = segmentbase + index;
        let op1 : bits(esize) = GetElem{esize, VL}(operand1, e);
        let op2 : bits(esize) = GetElem{esize, VL}(operand2, s);
        var sum : bits(esize) = GetElem{esize, VL}(operand3, e);
        sum = FP8DotAddFP{esize, esize}(sum, op1, op2, FPCR(), FPMR());
        result = SetElem{VL, esize}(result, e, sum);
    end;
    Z{VL}(da) = result;

</div>

###### Operational Information

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
