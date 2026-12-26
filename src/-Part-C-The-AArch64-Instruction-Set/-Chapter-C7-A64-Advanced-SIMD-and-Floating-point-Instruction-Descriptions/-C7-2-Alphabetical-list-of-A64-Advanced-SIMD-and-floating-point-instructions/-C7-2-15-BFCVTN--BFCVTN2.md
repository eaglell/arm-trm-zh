##### ​C7.2.15
BFCVTN, BFCVTN2

##### C7.2.15 BFCVTN, BFCVTN2

Single-precision convert to BFloat16 (vector)

This instruction reads each single-precision element in the SIMD&FP source vector, converts each value to BFloat16 format, and writes the results in the lower or upper half of the SIMD&FP destination vector. The result elements are half the width of the source elements.

The `BFCVTN` instruction writes the half-width results to the lower half of the 128-bit SIMD&FP destination vector and clears the upper half to zero. The `BFCVTN2` instruction writes the results to the upper half of the 128-bit SIMD&FP destination vector without affecting the lower half.

###### Vector single-precision to BFloat16

###### (FEAT_BF16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a26d?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a26d" />

</div>

###### Encoding

<div>

    BFCVTN{2}  <Vd>.<Ta>, <Vn>.4S

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_BF16) then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let part : integer = UInt(Q);
    let esize : integer{} = 16;
    let elements : integer{} = 64 DIV esize;

</div>

###### Assembler Symbols

2  
<a href="" id="isa_bfcvtn_advsimd_s_2_option">​</a>

Is the second and upper half specifier. If present, it causes the operation to be performed on the upper 64 bits of the registers holding the narrower elements, and is encoded in “Q”:

| **Q** | **2**       |
|-------|-------------|
| `0`   | `[absent]`  |
| `1`   | `[present]` |

<!-- -->

\<Vd\>  
<a href="" id="isa_bfcvtn_advsimd_vd">​</a>

Is the name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Ta\>  
<a href="" id="isa_bfcvtn_advsimd_ta_option__7">​</a>

Is an arrangement specifier, encoded in “Q”:

| **Q** | **\<Ta\>** |
|-------|------------|
| `0`   | `4H`       |
| `1`   | `8H`       |

<!-- -->

\<Vn\>  
<a href="" id="isa_bfcvtn_advsimd_vn">​</a>

Is the name of the SIMD&FP source register, encoded in the “Rn” field.

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    let operand : bits(128) = V{128}(n);
    var result : bits(64);
    for e = 0 to elements-1 do
        let opelt : bits(2*esize) = GetElem{2*esize, 128}(operand, e);
        let converted : bits(esize) = FPConvertBF(opelt, FPCR());
        result = SetElem{64, esize}(result, e, converted);
    end;
    Vpart{64}(d, part) = result;

</div>
