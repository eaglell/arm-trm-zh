##### ​C9.2.114
FMOPA (widening, 4-way)

##### C9.2.114 FMOPA (widening, 4-way)

8-bit floating-point sum of outer products to single-precision, accumulating

This instruction works with a 32-bit element ZA tile.

This instruction multiplies the SVL<sub>S</sub>×4 sub-matrix of 8-bit floating-point values in the first source vector by the 4×SVL<sub>S</sub> sub-matrix of 8-bit floating-point values in the second source vector.

Each source vector is independently predicated by a corresponding governing predicate. When an 8-bit source element is Inactive it is treated as having the value +0.0, but if both groups of source vector elements that correspond to a 32-bit destination element contain Inactive elements, then the destination element remains unmodified.

The resulting SVL<sub>S</sub>×SVL<sub>S</sub> unrounded sum-of-products is scaled by 2<sup>-UInt(FPMR.LSCALE)</sup>, before being added without intermediate rounding to the destination ZA tile. This is equivalent to performing a downscaled 4-way dot product and accumulate to each of the destination tile elements.

Each 32-bit container of the first source vector holds 4 consecutive column elements of each row of a SVL<sub>S</sub>×4 sub-matrix. Similarly, each 32-bit container of the second source vector holds 4 consecutive row elements of each column of a 4×SVL<sub>S</sub> sub-matrix.

The 8-bit floating-point encoding format for the elements of the first source vector and the second source vector is selected by `FPMR.F8S1` and `FPMR.F8S2` respectively.

###### SME2

###### (FEAT_SME_F8F32)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a84b?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a84b" />

</div>

###### Encoding

<div>

    FMOPA  <ZAda>.S, <Pn>/M, <Pm>/M, <Zn>.B, <Zm>.B

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME_F8F32) then EndOfDecode(Decode_UNDEF); end;
    let a : integer = UInt(Pn);
    let b : integer = UInt(Pm);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(ZAda);

</div>

###### Assembler Symbols

\<ZAda\>  
<a href="" id="isa_fmopa_za32_pp_z8z8_zada__0to3">​</a>

Is the name of the ZA tile ZA0-ZA3, encoded in the “ZAda” field.

<!-- -->

\<Pn\>  
<a href="" id="isa_fmopa_za32_pp_z8z8_pn">​</a>

Is the name of the first governing scalable predicate register P0-P7, encoded in the “Pn” field.

<!-- -->

\<Pm\>  
<a href="" id="isa_fmopa_za32_pp_z8z8_pm">​</a>

Is the name of the second governing scalable predicate register P0-P7, encoded in the “Pm” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_fmopa_za32_pp_z8z8_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_fmopa_za32_pp_z8z8_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

###### Operation

<div>

    CheckFPMREnabled();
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
            var prow : array [[4]] of boolean;
            var pcol : array [[4]] of boolean;
            var any_active : boolean = FALSE;
            for i = 0 to 3 do
                prow[[i]] = ActivePredicateElement{PL}(mask1, 4*row + i, 8);
                pcol[[i]] = ActivePredicateElement{PL}(mask2, 4*col + i, 8);
                any_active = any_active || (prow[[i]] && pcol[[i]]);
            end;
            if any_active then
                var sum : bits(32) = GetElem{32, dim*dim*32}(operand3, row*dim+col);
                var rowop : bits(32) = Zeros{32};
                var colop : bits(32) = Zeros{32};
                for i = 0 to 3 do
                    if prow[[i]] then
                        let rowelem : bits(8) = GetElem{8, VL}(operand1, 4*row + i);
                        rowop = SetElem{32, 8}(rowop, i, rowelem);
                    end;
                    if pcol[[i]] then
                        let colelem : bits(8) = GetElem{8, VL}(operand2, 4*col + i);
                        colop = SetElem{32, 8}(colop, i, colelem);
                    end;
                end;
                sum = FP8DotAddFP{32, 32}(sum, rowop, colop, FPCR(), FPMR());
                result = SetElem{dim*dim*32, 32}(result, row*dim+col, sum);
            else
                let op3elt : bits(32) = GetElem{32, dim*dim*32}(operand3, row*dim+col);
                result = SetElem{dim*dim*32, 32}(result, row*dim+col, op3elt);
            end;
        end;
    end;
    ZAtile{dim*dim*32}(da, 32) = result;

</div>
