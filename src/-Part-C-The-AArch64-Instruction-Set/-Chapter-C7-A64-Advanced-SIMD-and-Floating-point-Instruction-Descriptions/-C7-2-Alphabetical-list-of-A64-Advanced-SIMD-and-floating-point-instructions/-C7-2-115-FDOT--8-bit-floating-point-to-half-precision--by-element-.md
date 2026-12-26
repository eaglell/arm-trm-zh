##### ​C7.2.115
FDOT (8-bit floating-point to half-precision, by
element)

##### C7.2.115 FDOT (8-bit floating-point to half-precision, by element)

8-bit floating-point dot product to half-precision (vector, by element)

This instruction calculates the fused sum-of-products of a pair of 8-bit floating-point values in the 16-bit elements of the first source vector and a pair of 8-bit floating-point values in the indexed 16-bit element of the second source vector. The unrounded sum-of-products is scaled by 2<sup>-UInt(FPMR.LSCALE\[3:0\])</sup>, before being added without intermediate rounding to the corresponding half-precision element of the destination vector.

The 8-bit floating-point pairs within the second source vector are specified using an immediate index.

The 8-bit floating-point encoding format for the elements of the first source vector is selected by <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr">FPMR</a>.F8S1. The 8-bit floating-point encoding format for the elements of the second source vector is selected by <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr">FPMR</a>.F8S2.

###### Advanced SIMD

###### (FEAT_FP8DOT2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b336?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b336" />

</div>

###### Encoding

<div>

    FDOT  <Vd>.<Ta>, <Vn>.<Tb>, <Vm>.2B[<index>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_FP8DOT2) then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(‘0’::Rm);
    let i : integer{} = UInt(H::L::M);
    let datasize : integer{} = if Q == ‘1’ then 128 else 64;
    let esize : integer{} = 16;
    let elements : integer{} = datasize DIV esize;

</div>

###### Assembler Symbols

\<Vd\>  
<a href="" id="isa_fdot_advsimd_2wayelem_vd">​</a>

Is the name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Ta\>  
<a href="" id="isa_fdot_advsimd_2wayelem_ta_option__7">​</a>

Is an arrangement specifier, encoded in “Q”:

| **Q** | **\<Ta\>** |
|-------|------------|
| `0`   | `4H`       |
| `1`   | `8H`       |

<!-- -->

\<Vn\>  
<a href="" id="isa_fdot_advsimd_2wayelem_vn__2">​</a>

Is the name of the first SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Tb\>  
<a href="" id="isa_fdot_advsimd_2wayelem_tb_option__7">​</a>

Is an arrangement specifier, encoded in “Q”:

| **Q** | **\<Tb\>** |
|-------|------------|
| `0`   | `8B`       |
| `1`   | `16B`      |

<!-- -->

\<Vm\>  
<a href="" id="isa_fdot_advsimd_2wayelem_vm__2">​</a>

Is the name of the second SIMD&FP source register, in the range V0 to V15, encoded in the “Rm” field.

<!-- -->

\<index\>  
<a href="" id="isa_fdot_advsimd_2wayelem_h_l_m">​</a>

Is the immediate index of a pair of 8-bit elements, in the range 0 to 7, encoded in the “H:L:M” fields.

###### Operation

<div>

    CheckFPMREnabled(); AArch64_CheckFPAdvSIMDEnabled();
    let operand1 : bits(datasize) = V{datasize}(n);
    let operand2 : bits(128) = V{128}(m);
    let operand3 : bits(datasize) = V{datasize}(d);
    var result : bits(datasize);
    for e = 0 to elements-1 do
        let op1 : bits(esize) = GetElem{esize, datasize}(operand1, e);
        let op2 : bits(esize) = GetElem{esize, 128}(operand2, i);
        let sum : bits(esize) = GetElem{esize, datasize}(operand3, e);
        let dot_sum : bits(esize) = FP8DotAddFP{esize, esize}(sum, op1, op2, FPCR(), FPMR());
        result = SetElem{datasize, esize}(result, e, dot_sum);
    end;
    V{datasize}(d) = result;

</div>
