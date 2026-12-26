##### ​C9.2.45
BFMOPS (widening)

##### C9.2.45 BFMOPS (widening)

BFloat16 sum of outer products to single-precision, subtracting

This instruction works with a 32-bit element ZA tile.

This instruction multiplies the SVL<sub>S</sub>×2 sub-matrix of BFloat16 values in the first source vector by the 2×SVL<sub>S</sub> sub-matrix of BFloat16 values in the second source vector.

Each source vector is independently predicated by a corresponding governing predicate. When a 16-bit source element is Inactive it is treated as having the value +0.0, but if both pairs of source vector elements that correspond to a 32-bit destination element contain Inactive elements, then the destination element remains unmodified.

If FEAT_EBF16 is not implemented or FPCR.EBF is 0, the products are rounded before they are summed to generate the sum-of-products. If FEAT_EBF16 is implemented and FPCR.EBF is 1, the products are summed to generate the sum-of-products without intermediate rounding.

The resulting SVL<sub>S</sub>×SVL<sub>S</sub> sum-of-products is rounded before being subtracted from the destination ZA tile. This is equivalent to performing a 2-way dot product and subtract from each of the destination tile elements.

Each 32-bit container of the first source vector holds 2 consecutive column elements of each row of a SVL<sub>S</sub>×2 sub-matrix. Similarly, each 32-bit container of the second source vector holds 2 consecutive row elements of each column of a 2×SVL<sub>S</sub> sub-matrix.

This instruction follows SME BFloat16 numerical behaviors.

###### SME

###### (FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a432?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a432" />

</div>

###### Encoding

<div>

    BFMOPS  <ZAda>.S, <Pn>/M, <Pm>/M, <Zn>.H, <Zm>.H

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME) then EndOfDecode(Decode_UNDEF); end;
    let a : integer = UInt(Pn);
    let b : integer = UInt(Pm);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(ZAda);

</div>

###### Assembler Symbols

\<ZAda\>  
<a href="" id="isa_bfmops_za32_pp_zz_zada__0to3">​</a>

Is the name of the ZA tile ZA0-ZA3, encoded in the “ZAda” field.

<!-- -->

\<Pn\>  
<a href="" id="isa_bfmops_za32_pp_zz_pn">​</a>

Is the name of the first governing scalable predicate register P0-P7, encoded in the “Pn” field.

<!-- -->

\<Pm\>  
<a href="" id="isa_bfmops_za32_pp_zz_pm">​</a>

Is the name of the second governing scalable predicate register P0-P7, encoded in the “Pm” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_bfmops_za32_pp_zz_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_bfmops_za32_pp_zz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

###### Operation

<div>

    CheckStreamingSVEAndZAEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let dim : integer{} = VL DIV 32;
    let mask1 : bits(PL) = P{PL}(a);
    let mask2 : bits(PL) = P{PL}(b);
    let operand1 : bits(VL) = Z{VL}(n);
    let operand2 : bits(VL) = Z{VL}(m);
    let operand3 : bits(dim*dim*32) = ZAtile{dim*dim*32}(da, 32);
    var result : bits(dim*dim*32);
    for row = 0 to dim-1 do
        for col = 0 to dim-1 do
            // determine row/col predicates
            let prow_0 : boolean = ActivePredicateElement{PL}(mask1, 2*row + 0, 16);
            let prow_1 : boolean = ActivePredicateElement{PL}(mask1, 2*row + 1, 16);
            let pcol_0 : boolean = ActivePredicateElement{PL}(mask2, 2*col + 0, 16);
            let pcol_1 : boolean = ActivePredicateElement{PL}(mask2, 2*col + 1, 16);
            var sum : bits(32) = GetElem{32, dim*dim*32}(operand3, row*dim+col);
            if (prow_0 && pcol_0) || (prow_1 && pcol_1) then
                var erow_0 : bits(16) = if prow_0 then GetElem{16, VL}(operand1, 2*row + 0)
                                        else FPZero{16}(‘0’);
                var erow_1 : bits(16) = if prow_1 then GetElem{16, VL}(operand1, 2*row + 1)
                                        else FPZero{16}(‘0’);
                let ecol_0 : bits(16) = if pcol_0 then GetElem{16, VL}(operand2, 2*col + 0)
                                        else FPZero{16}(‘0’);
                let ecol_1 : bits(16) = if pcol_1 then GetElem{16, VL}(operand2, 2*col + 1)
                                        else FPZero{16}(‘0’);
                let honor_altfp : boolean = FALSE;   // Alternate handling ignored
                if prow_0 then erow_0 = BFNeg(erow_0, honor_altfp); end;
                if prow_1 then erow_1 = BFNeg(erow_1, honor_altfp); end;
                sum = BFDotAdd(sum, erow_0, erow_1, ecol_0, ecol_1, FPCR());
            end;
            result = SetElem{dim*dim*32, 32}(result, row*dim+col, sum);
        end;
    end;
    ZAtile{dim*dim*32}(da, 32) = result;

</div>
