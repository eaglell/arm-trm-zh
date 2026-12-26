##### ​C7.2.55
FAMAX

##### C7.2.55 FAMAX

Floating-point absolute maximum

This instruction determines the maximum absolute value from floating-point elements of the first source vector and the corresponding floating-point elements of the second source vector, and places the results in the corresponding elements of the destination vector.

The behavior is as follows:

- Alternate floating-point behaviors do not apply, as if FPCR.AH is 0.
- When FPCR.DN is 0, if either element is a NaN, the result is a quiet NaN derived as follows:
  - If at least one element is a signaling NaN, the result is a quiet NaN derived from the first signaling NaN element.
  - Otherwise, the result is a quiet NaN derived from the first NaN element.
- When FPCR.DN is 1, if either element is a NaN, the result is the default NaN, with the sign bit set to 0.
- Denormalized inputs and results are never flushed to zero, as if FPCR.{FZ, FZ16, FIZ} are all 0.
- Denormalized inputs never generate an Input Denormal floating-point exception.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-55-FAMAX?lang=en#isa_famax_advsimd_iclass_half_precision" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-55-FAMAX?lang=en#isa_famax_advsimd_iclass_half_precision">Half-precision</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-55-FAMAX?lang=en#isa_famax_advsimd_iclass_single_precision_and_double_precision" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-55-FAMAX?lang=en#isa_famax_advsimd_iclass_single_precision_and_double_precision">Single-precision and double-precision</a>

###### Half-precision

###### (FEAT_AdvSIMD && FEAT_FAMINMAX)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b2fa?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b2fa" />

</div>

###### Encoding

<div>

    FAMAX  <Vd>.<T>, <Vn>.<T>, <Vm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) || !IsFeatureImplemented(FEAT_FAMINMAX) then
        EndOfDecode(Decode_UNDEF);
    end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rm);
    let esize : integer{} = 16;
    let datasize : integer{} = if Q == ‘1’ then 128 else 64;
    let elements : integer = datasize DIV esize;

</div>

###### Single-precision and double-precision

###### (FEAT_AdvSIMD && FEAT_FAMINMAX)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b211?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b211" />

</div>

###### Encoding

<div>

    FAMAX  <Vd>.<T>, <Vn>.<T>, <Vm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) || !IsFeatureImplemented(FEAT_FAMINMAX) then
        EndOfDecode(Decode_UNDEF);
    end;
    if Q == ‘0’ && size == ‘11’ then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rm);
    let esize : integer{} = 8 << UInt(size);
    let datasize : integer{} = if Q == ‘1’ then 128 else 64;
    let elements : integer = datasize DIV esize;

</div>

###### Assembler Symbols

\<Vd\>  
<a href="" id="isa_famax_advsimd_vd">​</a>

Is the name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<T\>  
<a href="" id="isa_famax_advsimd_t_option__4">​</a>

For the “Half-precision” variant: is an arrangement specifier, encoded in “Q”:

| **Q** | **\<T\>** |
|-------|-----------|
| `0`   | `4H`      |
| `1`   | `8H`      |

<a href="" id="isa_famax_advsimd_t_option__19">​</a>

For the “Single-precision and double-precision” variant: is an arrangement specifier, encoded in “size\<0\>:Q”:

| **size\<0\>** | **Q** | **\<T\>**  |
|---------------|-------|------------|
| `0`           | `0`   | `2S`       |
| `0`           | `1`   | `4S`       |
| `1`           | `0`   | `RESERVED` |
| `1`           | `1`   | `2D`       |

<!-- -->

\<Vn\>  
<a href="" id="isa_famax_advsimd_vn__2">​</a>

Is the name of the first SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Vm\>  
<a href="" id="isa_famax_advsimd_vm">​</a>

Is the name of the second SIMD&FP source register, encoded in the “Rm” field.

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    let operand1 : bits(datasize) = V{datasize}(n);
    let operand2 : bits(datasize) = V{datasize}(m);
    var result : bits(datasize);
    for e = 0 to elements-1 do
        let op1 : bits(esize) = GetElem{esize, datasize}(operand1, e);
        let op2 : bits(esize) = GetElem{esize, datasize}(operand2, e);
        let extremum : bits(esize) = FPAbsMax{esize}(op1, op2, FPCR());
        result = SetElem{datasize, esize}(result, e, extremum);
    end;
    V{datasize}(d) = result;

</div>
