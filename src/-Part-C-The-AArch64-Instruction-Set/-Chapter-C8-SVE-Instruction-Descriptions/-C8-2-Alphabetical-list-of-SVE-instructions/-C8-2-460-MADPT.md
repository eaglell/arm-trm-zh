##### ​C8.2.460
MADPT

##### C8.2.460 MADPT

Multiply-add checked pointer vectors to multiplicand

This instruction multiplies, with overflow check, the elements of the first and second source vectors and adds the results of multiplication, with pointer check, to elements of the third (addend) vector. The final results are destructively placed in the destination and first source (multiplicand) vector.

This instruction is illegal when executed in Streaming SVE mode, unless FEAT_SME_FA64 is implemented and enabled.

###### SVE2

###### (FEAT_SVE && FEAT_CPA)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89afa?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89afa" />

</div>

###### Encoding

<div>

    MADPT  <Zdn>.D, <Zm>.D, <Za>.D

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) || !IsFeatureImplemented(FEAT_CPA) then
        EndOfDecode(Decode_UNDEF);
    end;
    let dn : integer = UInt(Zdn);
    let m : integer  = UInt(Zm);
    let a : integer  = UInt(Za);

</div>

###### Assembler Symbols

\<Zdn\>  
<a href="" id="isa_madpt_z_zzz_zdn">​</a>

Is the name of the first source and destination scalable vector register, encoded in the “Zdn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_madpt_z_zzz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

<!-- -->

\<Za\>  
<a href="" id="isa_madpt_z_zzz_za">​</a>

Is the name of the third source scalable vector register, encoded in the “Za” field.

###### Operation

<div>

    CheckNonStreamingSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV 64;
    let operand1 : bits(VL) = Z{VL}(dn);
    let operand2 : bits(VL) = Z{VL}(m);
    let operand3 : bits(VL) = Z{VL}(a);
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
    Z{VL}(dn) = result;

</div>

###### Operational Information

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
