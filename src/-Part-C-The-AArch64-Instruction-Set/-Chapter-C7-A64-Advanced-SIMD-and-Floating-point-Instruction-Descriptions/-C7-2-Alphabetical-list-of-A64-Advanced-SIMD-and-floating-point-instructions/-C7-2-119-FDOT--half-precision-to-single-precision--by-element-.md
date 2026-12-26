##### ​C7.2.119 FDOT (half-precision to
single-precision, by element)

##### C7.2.119 FDOT (half-precision to single-precision, by element)

Half-precision dot product to single-precision (vector, by element)

This instruction calculates the fused sum-of-products of a pair of half-precision values in the 32-bit elements of the first source vector and a pair of half-precision values in the indexed 32-bit element of the second source vector. The sum-of-products is rounded before being added to the corresponding single-precision element of the destination vector.

###### Advanced SIMD

###### (FEAT_F16F32DOT)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89fc1?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89fc1" />

</div>

###### Encoding

<div>

    FDOT  <Vd>.<Ta>, <Vn>.<Tb>, <Vm>.2H[<index>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_F16F32DOT) then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(M::Rm);
    let i : integer{} = UInt(H::L);
    let datasize : integer{} = 64 << UInt(Q);
    let elements : integer{} = datasize DIV 32;

</div>

###### Assembler Symbols

\<Vd\>  
<a href="" id="isa_fdot_advsimd_elt_fp16fp32_vd">​</a>

Is the name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Ta\>  
<a href="" id="isa_fdot_advsimd_elt_fp16fp32_ta_option__6">​</a>

Is an arrangement specifier, encoded in “Q”:

| **Q** | **\<Ta\>** |
|-------|------------|
| `0`   | `2S`       |
| `1`   | `4S`       |

<!-- -->

\<Vn\>  
<a href="" id="isa_fdot_advsimd_elt_fp16fp32_vn__2">​</a>

Is the name of the first SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Tb\>  
<a href="" id="isa_fdot_advsimd_elt_fp16fp32_tb_option__8">​</a>

Is an arrangement specifier, encoded in “Q”:

| **Q** | **\<Tb\>** |
|-------|------------|
| `0`   | `4H`       |
| `1`   | `8H`       |

<!-- -->

\<Vm\>  
<a href="" id="isa_fdot_advsimd_elt_fp16fp32_m_rm">​</a>

Is the name of the second SIMD&FP source register, encoded in the “M:Rm” fields.

<!-- -->

\<index\>  
<a href="" id="isa_fdot_advsimd_elt_fp16fp32_h_l__2">​</a>

Is the immediate index of a pair of 16-bit elements in the range 0 to 3, encoded in the “H:L” fields.

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    let operand1 : bits(datasize) = V{datasize}(n);
    let operand2 : bits(128) = V{128}(m);
    let operand3 : bits(datasize) = V{datasize}(d);
    var result : bits(datasize);
    for e = 0 to elements-1 do
        let elt1_a : bits(16) = GetElem{16, datasize}(operand1, 2 * e + 0);
        let elt1_b : bits(16) = GetElem{16, datasize}(operand1, 2 * e + 1);
        let elt2_a : bits(16) = GetElem{16, 128}(operand2, 2 * i + 0);
        let elt2_b : bits(16) = GetElem{16, 128}(operand2, 2 * i + 1);
        let sum : bits(32) = GetElem{32, datasize}(operand3, e);
        let dot_sum : bits(32) = FPDotAdd(sum, elt1_a, elt1_b, elt2_a, elt2_b, FPCR());
        result = SetElem{datasize, 32}(result, e, dot_sum);
    end;
    V{datasize}(d) = result;

</div>
