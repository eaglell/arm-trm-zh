##### ​C8.2.63
BFMLS (vectors)

##### C8.2.63 BFMLS (vectors)

BFloat16 fused multiply-subtract

This instruction multiplies the Active BFloat16 elements of the first and second source vectors. The products are subtracted without intermediate rounding from the corresponding BFloat16 elements of the destination vector. Inactive elements in the destination vector register remain unmodified.

This instruction follows SVE2 non-widening BFloat16 numerical behaviors.

###### SVE2

###### (FEAT_SVE_B16B16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a8e6?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a8e6" />

</div>

###### Encoding

<div>

    BFMLS  <Zda>.H, <Pg>/M, <Zn>.H, <Zm>.H

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE_B16B16) then EndOfDecode(Decode_UNDEF); end;
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(Zda);

</div>

###### Assembler Symbols

\<Zda\>  
<a href="" id="isa_bfmls_z_p_zzz_zda">​</a>

Is the name of the third source and destination scalable vector register, encoded in the “Zda” field.

<!-- -->

\<Pg\>  
<a href="" id="isa_bfmls_z_p_zzz_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_bfmls_z_p_zzz_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_bfmls_z_p_zzz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

###### Operation

<div>

    if IsFeatureImplemented(FEAT_SME2) then
        CheckSVEEnabled();
    else
        CheckNonStreamingSVEEnabled();
    end;
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer{} = VL DIV 16;
    let mask : bits(PL) = P{PL}(g);
    let op1 : bits(VL) = if AnyActiveElement{PL}(mask, 16) then Z{VL}(n) else Zeros{VL};
    let op2 : bits(VL) = if AnyActiveElement{PL}(mask, 16) then Z{VL}(m) else Zeros{VL};
    let op3 : bits(VL) = Z{VL}(da);
    var result : bits(VL);
    for e = 0 to elements-1 do
        var res : bits(16);
        if ActivePredicateElement{PL}(mask, e, 16) then
            let op1elt : bits(16) = GetElem{16, VL}(op1, e);
            let elem1 : bits(16) = BFNeg(op1elt);
            let elem2 : bits(16) = GetElem{16, VL}(op2, e);
            let op3elt : bits(16) = GetElem{16, VL}(op3, e);
            let elem3 : bits(16) = op3elt;
            let sum : bits(16) = BFMulAdd(elem3, elem1, elem2, FPCR());
            res = sum;
        else
            let op3elt : bits(16) = GetElem{16, VL}(op3, e);
            res = op3elt;
        end;
        result = SetElem{VL, 16}(result, e, res);
    end;
    Z{VL}(da) = result;

</div>

###### Operational Information

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` can be predicated or unpredicated.
- A predicated `MOVPRFX` must use the same governing predicate register as this instruction.
- A predicated `MOVPRFX` must use the larger of the destination element size and first source element size in the preferred disassembly of this instruction.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
