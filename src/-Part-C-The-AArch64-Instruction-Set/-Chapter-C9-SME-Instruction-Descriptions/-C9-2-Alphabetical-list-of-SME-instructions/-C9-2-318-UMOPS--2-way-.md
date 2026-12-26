##### ​C9.2.318
UMOPS (2-way)

##### C9.2.318 UMOPS (2-way)

Unsigned 16-bit integer sum of outer products to 32-bit integer, subtracting

This instruction works with a 32-bit element ZA tile.

This instruction multiplies the sub-matrix in the first source vector by the sub-matrix in the second source vector. The first source holds SVL<sub>S</sub>×2 sub-matrix of unsigned 16-bit integer values, and the second source holds 2×SVL<sub>S</sub> sub-matrix of unsigned 16-bit integer values.

Each source vector is independently predicated by a corresponding governing predicate. When a 16-bit source element is inactive, it is treated as having the value 0.

The resulting SVL<sub>S</sub>×SVL<sub>S</sub> widened 32-bit integer sum of outer products is then destructively subtracted from the 32-bit integer destination tile. This is equivalent to performing a 2-way dot product and subtract from each of the destination tile elements.

Each 32-bit container of the first source vector holds 2 consecutive column elements of each row of a SVL<sub>S</sub>×2 sub-matrix, and each 32-bit container of the second source vector holds 2 consecutive row elements of each column of a 2×SVL<sub>S</sub> sub-matrix.

###### SME2

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89c9b?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89c9b" />

</div>

###### Encoding

<div>

    UMOPS  <ZAda>.S, <Pn>/M, <Pm>/M, <Zn>.H, <Zm>.H

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 32;
    let a : integer = UInt(Pn);
    let b : integer = UInt(Pm);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(ZAda);
    let unsigned : boolean = TRUE;

</div>

###### Assembler Symbols

\<ZAda\>  
<a href="" id="isa_umops_za32_pp_zz_zada__0to3">​</a>

Is the name of the ZA tile ZA0-ZA3, encoded in the “ZAda” field.

<!-- -->

\<Pn\>  
<a href="" id="isa_umops_za32_pp_zz_pn">​</a>

Is the name of the first governing scalable predicate register P0-P7, encoded in the “Pn” field.

<!-- -->

\<Pm\>  
<a href="" id="isa_umops_za32_pp_zz_pm">​</a>

Is the name of the second governing scalable predicate register P0-P7, encoded in the “Pm” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_umops_za32_pp_zz_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_umops_za32_pp_zz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

###### Operation

<div>

    CheckStreamingSVEAndZAEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let dim : integer{} = VL DIV esize;
    let mask1 : bits(PL) = P{PL}(a);
    let mask2 : bits(PL) = P{PL}(b);
    let operand1 : bits(VL) = Z{VL}(n);
    let operand2 : bits(VL) = Z{VL}(m);
    let operand3 : bits(dim*dim*esize) = ZAtile{dim*dim*esize}(da, esize);
    var result : bits(dim*dim*esize);
    var prod : integer;
    for row = 0 to dim-1 do
        for col = 0 to dim-1 do
            var sum : bits(esize) = GetElem{esize, dim*dim*esize}(operand3, row*dim+col);
            for k = 0 to 1 do
                if (ActivePredicateElement{PL}(mask1, 2*row + k, esize DIV 2) &&
                      ActivePredicateElement{PL}(mask2, 2*col + k, esize DIV 2)) then
                    let op1elt : bits(esize DIV 2) = GetElem{esize DIV 2, VL}(operand1, 2*row + k);
                    let op2elt : bits(esize DIV 2) = GetElem{esize DIV 2, VL}(operand2, 2*col + k);
                    let element1 : integer = if unsigned then UInt(op1elt) else SInt(op1elt);
                    let element2 : integer = if unsigned then UInt(op2elt) else SInt(op2elt);
                    prod = element1 * element2;
                    sum = sum - prod;
                end;
            end;
            result = SetElem{dim*dim*esize, esize}(result, row*dim+col, sum);
        end;
    end;
    ZAtile{dim*dim*esize}(da, esize) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
