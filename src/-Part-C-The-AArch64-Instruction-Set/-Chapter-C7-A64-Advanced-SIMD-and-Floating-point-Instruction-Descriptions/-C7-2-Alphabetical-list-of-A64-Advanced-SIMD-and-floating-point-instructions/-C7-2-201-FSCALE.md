##### ​C7.2.201
FSCALE

##### C7.2.201 FSCALE

Floating-point adjust exponent by vector

This instruction multiplies the floating-point elements of the first source vector by 2.0 to the power of the signed integer values in the corresponding elements of the second source vector, and places the results in the corresponding elements of the destination vector.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-201-FSCALE?lang=en#isa_fscale_advsimd_iclass_half_precision" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-201-FSCALE?lang=en#isa_fscale_advsimd_iclass_half_precision">Half-precision</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-201-FSCALE?lang=en#isa_fscale_advsimd_iclass_single_precision_and_double_precision" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-201-FSCALE?lang=en#isa_fscale_advsimd_iclass_single_precision_and_double_precision">Single-precision and double-precision</a>

###### Half-precision

###### (FEAT_FP8)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a9b7?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a9b7" />

</div>

###### Encoding

<div>

    FSCALE  <Vd>.<T>, <Vn>.<T>, <Vm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_FP8) then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 16;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rm);
    let datasize : integer{} = if Q == ‘1’ then 128 else 64;
    let elements : integer = datasize DIV esize;

</div>

###### Single-precision and double-precision

###### (FEAT_FP8)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a462?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a462" />

</div>

###### Encoding

<div>

    FSCALE  <Vd>.<T>, <Vn>.<T>, <Vm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_FP8) then EndOfDecode(Decode_UNDEF); end;
    if Q == ‘0’ && size == ‘11’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rm);
    let datasize : integer{} = if Q == ‘1’ then 128 else 64;
    let elements : integer = datasize DIV esize;

</div>

###### Assembler Symbols

\<Vd\>  
<a href="" id="isa_fscale_advsimd_vd">​</a>

Is the name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<T\>  
<a href="" id="isa_fscale_advsimd_t_option__4">​</a>

For the “Half-precision” variant: is an arrangement specifier, encoded in “Q”:

| **Q** | **\<T\>** |
|-------|-----------|
| `0`   | `4H`      |
| `1`   | `8H`      |

<a href="" id="isa_fscale_advsimd_t_option__19">​</a>

For the “Single-precision and double-precision” variant: is an arrangement specifier, encoded in “size\<0\>:Q”:

| **size\<0\>** | **Q** | **\<T\>**  |
|---------------|-------|------------|
| `0`           | `0`   | `2S`       |
| `0`           | `1`   | `4S`       |
| `1`           | `0`   | `RESERVED` |
| `1`           | `1`   | `2D`       |

<!-- -->

\<Vn\>  
<a href="" id="isa_fscale_advsimd_vn__2">​</a>

Is the name of the first SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Vm\>  
<a href="" id="isa_fscale_advsimd_vm">​</a>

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
        let scaled : bits(esize) = FPScale{esize}(op1, SInt(op2), FPCR());
        result = SetElem{datasize, esize}(result, e, scaled);
    end;
    V{datasize}(d) = result;

</div>
