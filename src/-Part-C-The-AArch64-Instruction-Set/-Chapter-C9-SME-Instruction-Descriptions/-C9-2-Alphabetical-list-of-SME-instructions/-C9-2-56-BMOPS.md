##### ​C9.2.56
BMOPS

##### C9.2.56 BMOPS

Bitwise exclusive NOR population count outer product, subtracting

This instruction works with 32-bit element ZA tile. This instruction generates an outer product of the first source SVL<sub>S</sub>×1 vector and the second source 1×SVL<sub>S</sub> vector. Each outer product element is obtained as population count of the bitwise XNOR result of the corresponding 32-bit elements of the first source vector and the second source vector. Each source vector is independently predicated by a corresponding governing predicate. When either source vector element is inactive the corresponding destination tile element remains unmodified. The resulting SVL<sub>S</sub>×SVL<sub>S</sub> product is then destructively subtracted from the destination tile.

###### SME2

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a885?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a885" />

</div>

###### Encoding

<div>

    BMOPS  <ZAda>.S, <Pn>/M, <Pm>/M, <Zn>.S, <Zm>.S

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

</div>

###### Assembler Symbols

\<ZAda\>  
<a href="" id="isa_bmops_za_pp_zz_zada__0to3">​</a>

Is the name of the ZA tile ZA0-ZA3, encoded in the “ZAda” field.

<!-- -->

\<Pn\>  
<a href="" id="isa_bmops_za_pp_zz_pn">​</a>

Is the name of the first governing scalable predicate register P0-P7, encoded in the “Pn” field.

<!-- -->

\<Pm\>  
<a href="" id="isa_bmops_za_pp_zz_pm">​</a>

Is the name of the second governing scalable predicate register P0-P7, encoded in the “Pm” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_bmops_za_pp_zz_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_bmops_za_pp_zz_zm">​</a>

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
    for row = 0 to dim-1 do
        let element1 : bits(esize) = GetElem{esize, VL}(operand1, row);
        for col = 0 to dim-1 do
            let element2 : bits(esize) = GetElem{esize, VL}(operand2, col);
            let element3 : bits(esize) = GetElem{esize, dim*dim*esize}(operand3, row*dim + col);
            if (ActivePredicateElement{PL}(mask1, row, esize) &&
                  ActivePredicateElement{PL}(mask2, col, esize)) then
                let res : integer = BitCount(NOT(element1 XOR element2));
                result = SetElem{dim*dim*esize, esize}(result, row*dim + col, element3 - res);
            else
                result = SetElem{dim*dim*esize, esize}(result, row*dim + col, element3);
            end;
        end;
    end;
    ZAtile{dim*dim*esize}(da, esize) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
