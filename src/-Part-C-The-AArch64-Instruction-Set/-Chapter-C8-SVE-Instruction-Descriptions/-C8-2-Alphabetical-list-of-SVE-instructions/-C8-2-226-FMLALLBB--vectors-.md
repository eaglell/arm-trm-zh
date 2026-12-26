##### ​C8.2.226
FMLALLBB (vectors)

##### C8.2.226 FMLALLBB (vectors)

8-bit floating-point multiply-add to single-precision (bottom bottom)

This instruction multiplies the first 8-bit floating-point element in each 32-bit container of the first and second source vectors. The unrounded products are scaled by 2<sup>-UInt(FPMR.LSCALE)</sup> before being added without intermediate rounding to the corresponding single-precision elements of the destination vector. The 8-bit floating-point encoding format for the elements of the first source vector and the second source vector is selected by `FPMR.F8S1` and `FPMR.F8S2` respectively.

This instruction is unpredicated.

###### SVE2

###### ((FEAT_SVE2 && FEAT_FP8FMA) \|\| FEAT_SSVE_FP8FMA)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8adc4?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8adc4" />

</div>

###### Encoding

<div>

    FMLALLBB  <Zda>.S, <Zn>.B, <Zm>.B

</div>

###### Decode for this encoding

<div>

    if !HaveSVE2FP8FMA() then EndOfDecode(Decode_UNDEF); end;
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(Zda);
    let esize : integer{} = 32;

</div>

###### Assembler Symbols

\<Zda\>  
<a href="" id="isa_fmlallbb_z32_z8z8z8_zda">​</a>

Is the name of the third source and destination scalable vector register, encoded in the “Zda” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_fmlallbb_z32_z8z8z8_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_fmlallbb_z32_z8z8z8_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

###### Operation

<div>

    CheckFPMREnabled();
    if IsFeatureImplemented(FEAT_SSVE_FP8FMA) && IsFeatureImplemented(FEAT_FP8FMA) then
        CheckSVEEnabled();
    elsif IsFeatureImplemented(FEAT_FP8FMA) then
        CheckNonStreamingSVEEnabled();
    else
        CheckStreamingSVEEnabled();
    end;
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV esize;
    let operand1 : bits(VL) = Z{VL}(n);
    let operand2 : bits(VL) = Z{VL}(m);
    let operand3 : bits(VL) = Z{VL}(da);
    var result : bits(VL);
    for e = 0 to elements-1 do
        let element1 : bits(8) = GetElem{8, VL}(operand1, 4 * e + 0);
        let element2 : bits(8) = GetElem{8, VL}(operand2, 4 * e + 0);
        let element3 : bits(esize) = GetElem{esize, VL}(operand3, e);
        let sum : bits(esize) = FP8MulAddFP{esize}(element3, element1, element2, FPCR(),
                                                   FPMR());
        result = SetElem{VL, esize}(result, e, sum);
    end;
    Z{VL}(da) = result;

</div>

###### Operational Information

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
