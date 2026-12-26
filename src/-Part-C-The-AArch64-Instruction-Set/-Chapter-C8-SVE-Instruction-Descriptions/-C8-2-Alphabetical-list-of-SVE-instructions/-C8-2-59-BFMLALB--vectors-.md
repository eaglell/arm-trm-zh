##### ​C8.2.59
BFMLALB (vectors)

##### C8.2.59 BFMLALB (vectors)

BFloat16 multiply-add to single-precision (bottom)

This instruction widens the even-numbered BFloat16 elements of the first and second source vectors to single-precision format and multiplies them. The products are added without intermediate rounding to the corresponding single-precision elements of the destination vector.

This instruction is unpredicated.

###### SVE

###### ((FEAT_SVE \|\| FEAT_SME) && FEAT_BF16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89eb0?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89eb0" />

</div>

###### Encoding

<div>

    BFMLALB  <Zda>.S, <Zn>.H, <Zm>.H

</div>

###### Decode for this encoding

<div>

    if ((!IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME)) ||
        !IsFeatureImplemented(FEAT_BF16)) then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 32;
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(Zda);

</div>

###### Assembler Symbols

\<Zda\>  
<a href="" id="isa_bfmlalb_z_zzz_zda">​</a>

Is the name of the third source and destination scalable vector register, encoded in the “Zda” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_bfmlalb_z_zzz_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_bfmlalb_z_zzz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer = VL DIV esize;
    let op1 : bits(VL) = Z{VL}(n);
    let op2 : bits(VL) = Z{VL}(m);
    let op3 : bits(VL) = Z{VL}(da);
    var result : bits(VL);
    for e = 0 to elements-1 do
        let op1elt : bits(esize DIV 2) = GetElem{esize DIV 2, VL}(op1, 2*e + 0);
        let elem1 : bits(esize DIV 2) = op1elt;
        let elem2 : bits(esize DIV 2) = GetElem{esize DIV 2, VL}(op2, 2*e + 0);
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
