##### ​C9.2.281
SUMOPA (4-way)

##### C9.2.281 SUMOPA (4-way)

Signed by unsigned integer sum of outer products, accumulating

The 8-bit integer variant works with a 32-bit element ZA tile.

The 16-bit integer variant works with a 64-bit element ZA tile.

This instruction multiplies the sub-matrix in the first source vector by the sub-matrix in the second source vector. In case of the 8-bit integer variant, the first source holds SVL<sub>S</sub>×4 sub-matrix of signed 8-bit integer values, and the second source holds 4×SVL<sub>S</sub> sub-matrix of unsigned 8-bit integer values. In case of the 16-bit integer variant, the first source holds SVL<sub>D</sub>×4 sub-matrix of signed 16-bit integer values, and the second source holds 4×SVL<sub>D</sub> sub-matrix of unsigned 16-bit integer values.

Each source vector is independently predicated by a corresponding governing predicate. When an 8-bit source element in case of 8-bit integer variant or a 16-bit source element in case of 16-bit integer variant is Inactive, it is treated as having the value 0.

The resulting SVL<sub>S</sub>×SVL<sub>S</sub> widened 32-bit integer or SVL<sub>D</sub>×SVL<sub>D</sub> widened 64-bit integer sum of outer products is then destructively added to the 32-bit integer or 64-bit integer destination tile, respectively for 8-bit integer and 16-bit integer instruction variants. This is equivalent to performing a 4-way dot product and accumulate to each of the destination tile elements.

In case of the 8-bit integer variant, each 32-bit container of the first source vector holds 4 consecutive column elements of each row of a SVL<sub>S</sub>×4 sub-matrix, and each 32-bit container of the second source vector holds 4 consecutive row elements of each column of a 4×SVL<sub>S</sub> sub-matrix. In case of the 16-bit integer variant, each 64-bit container of the first source vector holds 4 consecutive column elements of each row of a SVL<sub>D</sub>×4 sub-matrix, and each 64-bit container of the second source vector holds 4 consecutive row elements of each column of a 4×SVL<sub>D</sub> sub-matrix.

ID_AA64SMFR0_EL1.I16I64 indicates whether the 16-bit integer variant is implemented.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-281-SUMOPA--4-way-?lang=en#isa_sumopa_za_pp_zz_iclass_32_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-281-SUMOPA--4-way-?lang=en#isa_sumopa_za_pp_zz_iclass_32_bit">32-bit</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-281-SUMOPA--4-way-?lang=en#isa_sumopa_za_pp_zz_iclass_64_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-281-SUMOPA--4-way-?lang=en#isa_sumopa_za_pp_zz_iclass_64_bit">64-bit</a>

###### 32-bit

###### (FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a98d?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a98d" />

</div>

###### Encoding

<div>

    SUMOPA  <ZAda>.S, <Pn>/M, <Pm>/M, <Zn>.B, <Zm>.B

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME) then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 32;
    let a : integer = UInt(Pn);
    let b : integer = UInt(Pm);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(ZAda);
    let op1_unsigned : boolean = FALSE;
    let op2_unsigned : boolean = TRUE;

</div>

###### 64-bit

###### (FEAT_SME_I16I64)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89ee5?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89ee5" />

</div>

###### Encoding

<div>

    SUMOPA  <ZAda>.D, <Pn>/M, <Pm>/M, <Zn>.H, <Zm>.H

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME_I16I64) then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 64;
    let a : integer = UInt(Pn);
    let b : integer = UInt(Pm);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(ZAda);
    let op1_unsigned : boolean = FALSE;
    let op2_unsigned : boolean = TRUE;

</div>

###### Assembler Symbols

\<ZAda\>  
<a href="" id="isa_sumopa_za_pp_zz_zada__0to3">​</a>

For the “32-bit” variant: is the name of the ZA tile ZA0-ZA3, encoded in the “ZAda” field.

<a href="" id="isa_sumopa_za_pp_zz_zada__0to7">​</a>

For the “64-bit” variant: is the name of the ZA tile ZA0-ZA7, encoded in the “ZAda” field.

<!-- -->

\<Pn\>  
<a href="" id="isa_sumopa_za_pp_zz_pn">​</a>

Is the name of the first governing scalable predicate register P0-P7, encoded in the “Pn” field.

<!-- -->

\<Pm\>  
<a href="" id="isa_sumopa_za_pp_zz_pm">​</a>

Is the name of the second governing scalable predicate register P0-P7, encoded in the “Pm” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_sumopa_za_pp_zz_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_sumopa_za_pp_zz_zm">​</a>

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
            for k = 0 to 3 do
                if (ActivePredicateElement{PL}(mask1, 4*row + k, esize DIV 4) &&
                      ActivePredicateElement{PL}(mask2, 4*col + k, esize DIV 4)) then
                    let op1elt : bits(esize DIV 4) = GetElem{esize DIV 4, VL}(operand1, 4*row + k);
                    let op2elt : bits(esize DIV 4) = GetElem{esize DIV 4, VL}(operand2, 4*col + k);
                    let element1 : integer = if op1_unsigned then UInt(op1elt) else SInt(op1elt);
                    let element2 : integer = if op2_unsigned then UInt(op2elt) else SInt(op2elt);
                    prod = element1 * element2;
                    sum = sum + prod;
                end;
            end;
            result = SetElem{dim*dim*esize, esize}(result, row*dim+col, sum);
        end;
    end;
    ZAtile{dim*dim*esize}(da, esize) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
