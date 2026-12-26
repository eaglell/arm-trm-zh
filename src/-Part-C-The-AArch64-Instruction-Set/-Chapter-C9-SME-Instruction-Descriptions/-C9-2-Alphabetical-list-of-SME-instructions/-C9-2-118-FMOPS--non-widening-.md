##### ​C9.2.118
FMOPS (non-widening)

##### C9.2.118 FMOPS (non-widening)

Floating-point outer product, subtracting

The half-precision variant works with a 16-bit element ZA tile.

The single-precision variant works with a 32-bit element ZA tile.

The double-precision variant works with a 64-bit element ZA tile.

This instruction generates an outer product of the first source vector and the second source vector. In case of the half-precision variant, the first source is SVL<sub>H</sub>×1 vector and the second source is 1×SVL<sub>H</sub> vector. In case of the single-precision variant, the first source is SVL<sub>S</sub>×1 vector and the second source is 1×SVL<sub>S</sub> vector. In case of the double-precision variant, the first source is SVL<sub>D</sub>×1 vector and the second source is 1×SVL<sub>D</sub> vector.

Each source vector is independently predicated by a corresponding governing predicate. When either source vector element is Inactive the corresponding destination tile element remains unmodified.

The resulting SVL<sub>H</sub>×SVL<sub>H</sub> outer product in case of the half-precision variant, SVL<sub>S</sub>×SVL<sub>S</sub> outer product in case of the single-precision variant, or SVL<sub>D</sub>×SVL<sub>D</sub> outer product in case of the double-precision variant is subtracted without intermediate rounding from the destination ZA tile. This is equivalent to performing a single multiply-subtract from each of the destination tile elements.

This instruction follows SME ZA-targeting floating-point behaviors.

It has encodings from 3 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-118-FMOPS--non-widening-?lang=en#isa_fmops_za_pp_zz_iclass_half_precision" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-118-FMOPS--non-widening-?lang=en#isa_fmops_za_pp_zz_iclass_half_precision">Half-precision</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-118-FMOPS--non-widening-?lang=en#isa_fmops_za_pp_zz_iclass_single_precision" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-118-FMOPS--non-widening-?lang=en#isa_fmops_za_pp_zz_iclass_single_precision">Single-precision</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-118-FMOPS--non-widening-?lang=en#isa_fmops_za_pp_zz_iclass_double_precision" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-118-FMOPS--non-widening-?lang=en#isa_fmops_za_pp_zz_iclass_double_precision">Double-precision</a>

###### Half-precision

###### (FEAT_SME_F16F16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a355?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a355" />

</div>

###### Encoding

<div>

    FMOPS  <ZAda>.H, <Pn>/M, <Pm>/M, <Zn>.H, <Zm>.H

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME_F16F16) then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 16;
    let a : integer = UInt(Pn);
    let b : integer = UInt(Pm);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(ZAda);

</div>

###### Single-precision

###### (FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89d27?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89d27" />

</div>

###### Encoding

<div>

    FMOPS  <ZAda>.S, <Pn>/M, <Pm>/M, <Zn>.S, <Zm>.S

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

</div>

###### Double-precision

###### (FEAT_SME_F64F64)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a434?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a434" />

</div>

###### Encoding

<div>

    FMOPS  <ZAda>.D, <Pn>/M, <Pm>/M, <Zn>.D, <Zm>.D

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME_F64F64) then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 64;
    let a : integer = UInt(Pn);
    let b : integer = UInt(Pm);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(ZAda);

</div>

###### Assembler Symbols

\<ZAda\>  
<a href="" id="isa_fmops_za_pp_zz_zada__0to1">​</a>

For the “Half-precision” variant: is the name of the ZA tile ZA0-ZA1, encoded in the “ZAda” field.

<a href="" id="isa_fmops_za_pp_zz_zada__0to3">​</a>

For the “Single-precision” variant: is the name of the ZA tile ZA0-ZA3, encoded in the “ZAda” field.

<a href="" id="isa_fmops_za_pp_zz_zada__0to7">​</a>

For the “Double-precision” variant: is the name of the ZA tile ZA0-ZA7, encoded in the “ZAda” field.

<!-- -->

\<Pn\>  
<a href="" id="isa_fmops_za_pp_zz_pn">​</a>

Is the name of the first governing scalable predicate register P0-P7, encoded in the “Pn” field.

<!-- -->

\<Pm\>  
<a href="" id="isa_fmops_za_pp_zz_pm">​</a>

Is the name of the second governing scalable predicate register P0-P7, encoded in the “Pm” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_fmops_za_pp_zz_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_fmops_za_pp_zz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

###### Operation

<div>

    CheckStreamingSVEAndZAEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let dim : integer{} = VL DIV esize;
    let mask1 : bits(PL) = P{PL}(a);
    let mask2 : bits(PL) = P{PL}(b);
    let op1 : bits(VL) = Z{VL}(n);
    let op2 : bits(VL) = Z{VL}(m);
    let op3 : bits(dim*dim*esize) = ZAtile{dim*dim*esize}(da, esize);
    var result : bits(dim*dim*esize);
    for row = 0 to dim-1 do
        for col = 0 to dim-1 do
            let elem2 : bits(esize) = GetElem{esize, VL}(op2, col);
            let elem3 : bits(esize) = GetElem{esize, dim*dim*esize}(op3, row*dim+col);
            if (ActivePredicateElement{PL}(mask1, row, esize) &&
                  ActivePredicateElement{PL}(mask2, col, esize)) then
                var elem1 : bits(esize) = GetElem{esize, VL}(op1, row);
                elem1 = FPNeg{esize}(elem1, FPCR());
                let sum : bits(esize) = FPMulAdd_ZA{esize}(elem3, elem1, elem2, FPCR());
                result = SetElem{dim*dim*esize, esize}(result, row*dim+col, sum);
            else
                result = SetElem{dim*dim*esize, esize}(result, row*dim+col, elem3);
            end;
        end;
    end;
    ZAtile{dim*dim*esize}(da, esize) = result;

</div>
