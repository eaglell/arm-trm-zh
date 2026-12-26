##### ​C8.2.60
BFMLALB (indexed)

##### C8.2.60 BFMLALB (indexed)

BFloat16 multiply-add by indexed element to single-precision (bottom)

This instruction widens the even-numbered BFloat16 elements of the first source vector, and the indexed BFloat16 element from the corresponding 128-bit segment of the second source vector, to single-precision format and multiplies them. The products are added without intermediate rounding to the corresponding single-precision elements of the destination vector.

This instruction is unpredicated.

###### SVE

###### ((FEAT_SVE \|\| FEAT_SME) && FEAT_BF16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b220?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b220" />

</div>

###### Encoding

<div>

    BFMLALB  <Zda>.S, <Zn>.H, <Zm>.H[<imm>]

</div>

###### Decode for this encoding

<div>

    if ((!IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME)) ||
        !IsFeatureImplemented(FEAT_BF16)) then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 32;
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(Zda);
    let index : integer = UInt(i3h::i3l);

</div>

###### Assembler Symbols

\<Zda\>  
<a href="" id="isa_bfmlalb_z_zzzi_zda">​</a>

Is the name of the third source and destination scalable vector register, encoded in the “Zda” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_bfmlalb_z_zzzi_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_bfmlalb_z_zzzi_zm__4">​</a>

Is the name of the second source scalable vector register Z0-Z7, encoded in the “Zm” field.

<!-- -->

\<imm\>  
<a href="" id="isa_bfmlalb_z_zzzi_imm__36">​</a>

Is the immediate index, in the range 0 to 7, encoded in the “i3h:i3l” fields.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer = VL DIV esize;
    let eltspersegment : integer = 128 DIV esize;
    let op1 : bits(VL) = Z{VL}(n);
    let op2 : bits(VL) = Z{VL}(m);
    let op3 : bits(VL) = Z{VL}(da);
    var result : bits(VL);
    for e = 0 to elements-1 do
        let segmentbase : integer = e - e MOD eltspersegment;
        let s : integer = 2 * segmentbase + index;
        let op1elt : bits(esize DIV 2) = GetElem{esize DIV 2, VL}(op1, 2*e + 0);
        let elem1 : bits(esize DIV 2) = op1elt;
        let elem2 : bits(esize DIV 2) = GetElem{esize DIV 2, VL}(op2, s);
        let elem3 : bits(esize) = GetElem{esize, VL}(op3, e);
        let sum : bits(esize) = BFMulAddH(elem3, elem1, elem2, FPCR());
        result = SetElem{VL, esize}(result, e, sum);
    end;
    Z{VL}(da) = result;

</div>

###### Operational Information

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
