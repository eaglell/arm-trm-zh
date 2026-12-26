##### ​C8.2.47
BFCLAMP

##### C8.2.47 BFCLAMP

BFloat16 clamp to minimum/maximum number

This instruction clamps each BFloat16 element in the destination vector to between the BFloat16 minimum value in the corresponding element of the first source vector and the BFloat16 maximum value in the corresponding element of the second source vector and destructively places the clamped results in the corresponding elements of the destination vector.

The behavior is as follows for each minimum number and maximum number operation:

- Negative zero compares less than positive zero.
- If one value is numeric and the other is a quiet NaN, the quiet NaN value is ignored and the result is the numeric value.
- When FPCR.DN is 0, if either value is a signaling NaN or if both values are NaNs, the result is a quiet NaN derived as follows:
  - If FPCR.AH is 0:
    - If at least one value is a signaling NaN, the result is a quiet NaN derived from the first signaling NaN value.
    - Otherwise, the result is a quiet NaN derived from the first NaN value.
  - If FPCR.AH is 1, the result is a quiet NaN derived from the first NaN value.
- When FPCR.DN is 1, if either value is a signaling NaN or if both values are NaNs, the result is default NaN.

This instruction follows SVE2 non-widening BFloat16 numerical behaviors.

This instruction is unpredicated.

ID_AA64ZFR0_EL1.B16B16 indicates whether this instruction is implemented.

###### SVE2

###### (FEAT_SVE_B16B16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a330?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a330" />

</div>

###### Encoding

<div>

    BFCLAMP  <Zd>.H, <Zn>.H, <Zm>.H

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE_B16B16) then EndOfDecode(Decode_UNDEF); end;
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let d : integer = UInt(Zd);

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_bfclamp_z_zz_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_bfclamp_z_zz_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_bfclamp_z_zz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

###### Operation

<div>

    if IsFeatureImplemented(FEAT_SME2) then
        CheckSVEEnabled();
    else
        CheckNonStreamingSVEEnabled();
    end;
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV 16;
    var result : bits(VL);
    let operand1 : bits(VL) = Z{VL}(n);
    let operand2 : bits(VL) = Z{VL}(m);
    let operand3 : bits(VL) = Z{VL}(d);
    for e = 0 to elements-1 do
        var res : bits(16);
        let element1 : bits(16) = GetElem{16, VL}(operand1, e);
        let element2 : bits(16) = GetElem{16, VL}(operand2, e);
        let element3 : bits(16) = GetElem{16, VL}(operand3, e);
        let maxelement : bits(16) = BFMaxNum{16}(element1, element3, FPCR());
        res = BFMinNum{16}(maxelement, element2, FPCR());
        result = SetElem{VL, 16}(result, e, res);
    end;
    Z{VL}(d) = result;

</div>

###### Operational Information

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
