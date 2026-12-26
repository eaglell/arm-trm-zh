##### ​C8.2.464
MLAPT

##### C8.2.464 MLAPT

Multiply-add checked pointer vectors

This instruction multiplies, with overflow check, the elements of the first and second source vectors and adds the results of multiplication, with pointer check, to elements of the third source (addend) vector. The final results are destructively placed in the destination and third source (addend) vector.

This instruction is illegal when executed in Streaming SVE mode, unless FEAT_SME_FA64 is implemented and enabled.

###### SVE2

###### (FEAT_SVE && FEAT_CPA)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a1c0?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a1c0" />

</div>

###### Encoding

<div>

    MLAPT  <Zda>.D, <Zn>.D, <Zm>.D

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) || !IsFeatureImplemented(FEAT_CPA) then
        EndOfDecode(Decode_UNDEF);
    end;
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(Zda);

</div>

###### Assembler Symbols

\<Zda\>  
<a href="" id="isa_mlapt_z_zzz_zda">​</a>

Is the name of the third source and destination scalable vector register, encoded in the “Zda” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_mlapt_z_zzz_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_mlapt_z_zzz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

###### Operation

<div>

    CheckNonStreamingSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV 64;
    let operand1 : bits(VL) = Z{VL}(n);
    let operand2 : bits(VL) = Z{VL}(m);
    let operand3 : bits(VL) = Z{VL}(da);
    var result : bits(VL);
    for e = 0 to elements-1 do
        let element1 : bits(64) = GetElem{64, VL}(operand1, e);
        let element2 : bits(64) = GetElem{64, VL}(operand2, e);
        let product : integer = SInt(element1) * SInt(element2);
        let overflow : boolean = (product != SInt(product[63:0]));
        let addend : bits(64) = GetElem{64, VL}(operand3, e);
        let address : bits(64) = PointerMultiplyAddCheck(addend + product, addend, overflow);
        result = SetElem{VL, 64}(result, e, address);
    end;
    Z{VL}(da) = result;

</div>

###### Operational Information

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
