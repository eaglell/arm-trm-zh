##### ​C8.2.64
BFMLS (indexed)

##### C8.2.64 BFMLS (indexed)

BFloat16 fused multiply-subtract by indexed element

This instruction multiplies the BFloat16 elements of the first source vector by the indexed BFloat16 element from the corresponding 128-bit segment of the second source vector. The products are subtracted without intermediate rounding from the corresponding BFloat16 elements of the destination vector.

The elements within the second source vector are specified using an immediate index that selects the same element position within each 128-bit vector segment.

This instruction follows SVE2 non-widening BFloat16 numerical behaviors.

This instruction is unpredicated.

###### SVE2

###### (FEAT_SVE_B16B16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a39f?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a39f" />

</div>

###### Encoding

<div>

    BFMLS  <Zda>.H, <Zn>.H, <Zm>.H[<imm>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE_B16B16) then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 16;
    let index : integer = UInt(i3h::i3l);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(Zda);

</div>

###### Assembler Symbols

\<Zda\>  
<a href="" id="isa_bfmls_z_zzzi_zda">​</a>

Is the name of the third source and destination scalable vector register, encoded in the “Zda” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_bfmls_z_zzzi_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_bfmls_z_zzzi_zm__4">​</a>

Is the name of the second source scalable vector register Z0-Z7, encoded in the “Zm” field.

<!-- -->

\<imm\>  
<a href="" id="isa_bfmls_z_zzzi_imm__36">​</a>

Is the immediate index, in the range 0 to 7, encoded in the “i3h:i3l” fields.

###### Operation

<div>

    if IsFeatureImplemented(FEAT_SME2) then
        CheckSVEEnabled();
    else
        CheckNonStreamingSVEEnabled();
    end;
    let VL : integer{} = CurrentVL();
    let elements : integer = VL DIV esize;
    let eltspersegment : integer = 128 DIV esize;
    let op1 : bits(VL) = Z{VL}(n);
    let op2 : bits(VL) = Z{VL}(m);
    var result : bits(VL) = Z{VL}(da);
    for e = 0 to elements-1 do
        let segmentbase : integer = e - e MOD eltspersegment;
        let s : integer = segmentbase + index;
        let elem2 : bits(esize) = GetElem{esize, VL}(op2, s);
        let op1elt : bits(esize) = GetElem{esize, VL}(op1, e);
        let elem1 : bits(esize) = BFNeg(op1elt);
        let elem3 : bits(esize) = GetElem{esize, VL}(result, e);
        let sum : bits(esize) = BFMulAdd(elem3, elem1, elem2, FPCR());
        result = SetElem{VL, esize}(result, e, sum);
    end;
    Z{VL}(da) = result;

</div>

###### Operational Information

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
