##### ​C9.2.46
BFMOPS (non-widening)

##### C9.2.46 BFMOPS (non-widening)

BFloat16 outer product, subtracting

This instruction works with a 16-bit element ZA tile.

This instruction generates a BFloat16 outer product of the first source vector and the second source vector. The first source is SVL<sub>H</sub>×1 vector and the second source is 1×SVL<sub>H</sub> vector.

Each source vector is independently predicated by a corresponding governing predicate. When either source vector element is Inactive the corresponding destination tile element remains unmodified.

The resulting SVL<sub>H</sub>×SVL<sub>H</sub> outer product is subtracted without intermediate rounding from the destination ZA tile. This is equivalent to performing a single multiply-subtract from each of the destination tile elements.

This instruction follows SME2 ZA-targeting non-widening BFloat16 numerical behaviors.

###### SME2

###### (FEAT_SME_B16B16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a82c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a82c" />

</div>

###### Encoding

<div>

    BFMOPS  <ZAda>.H, <Pn>/M, <Pm>/M, <Zn>.H, <Zm>.H

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME_B16B16) then EndOfDecode(Decode_UNDEF); end;
    let a : integer = UInt(Pn);
    let b : integer = UInt(Pm);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(ZAda);

</div>

###### Assembler Symbols

\<ZAda\>  
<a href="" id="isa_bfmops_za_pp_zz_zada__0to1">​</a>

Is the name of the ZA tile ZA0-ZA1, encoded in the “ZAda” field.

<!-- -->

\<Pn\>  
<a href="" id="isa_bfmops_za_pp_zz_pn">​</a>

Is the name of the first governing scalable predicate register P0-P7, encoded in the “Pn” field.

<!-- -->

\<Pm\>  
<a href="" id="isa_bfmops_za_pp_zz_pm">​</a>

Is the name of the second governing scalable predicate register P0-P7, encoded in the “Pm” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_bfmops_za_pp_zz_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_bfmops_za_pp_zz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

###### Operation

<div>

    CheckStreamingSVEAndZAEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let dim : integer{} = VL DIV 16;
    let mask1 : bits(PL) = P{PL}(a);
    let mask2 : bits(PL) = P{PL}(b);
    let op1 : bits(VL) = Z{VL}(n);
    let op2 : bits(VL) = Z{VL}(m);
    let op3 : bits(dim*dim*16) = ZAtile{dim*dim*16}(da, 16);
    var result : bits(dim*dim*16);
    for row = 0 to dim-1 do
        for col = 0 to dim-1 do
            let elem2 : bits(16) = GetElem{16, VL}(op2, col);
            let elem3 : bits(16) = GetElem{16, dim*dim*16}(op3, row*dim+col);
            if (ActivePredicateElement{PL}(mask1, row, 16) &&
                  ActivePredicateElement{PL}(mask2, col, 16)) then
                var elem1 : bits(16) = GetElem{16, VL}(op1, row);
                elem1 = BFNeg(elem1);
                let sum : bits(16) = BFMulAdd_ZA(elem3, elem1, elem2, FPCR());
                result = SetElem{dim*dim*16, 16}(result, row*dim+col, sum);
            else
                result = SetElem{dim*dim*16, 16}(result, row*dim+col, elem3);
            end;
        end;
    end;
    ZAtile{dim*dim*16}(da, 16) = result;

</div>
