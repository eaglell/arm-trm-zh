##### ​C7.2.13
BF1CVTL, BF1CVTL2, BF2CVTL, BF2CVTL2

##### C7.2.13 BF1CVTL, BF1CVTL2, BF2CVTL, BF2CVTL2

8-bit floating-point convert to BFloat16 (vector)

This instruction converts each 8-bit floating-point element from the lower or upper half of the source vector to BFloat16 while downscaling the value, and places the results in the 16-bit elements of the destination vector. `BF1CVTL` and `BF2CVTL` convert the elements from the lower half of the source vector while scaling the values by 2<sup>-UInt(FPMR.LSCALE\[5:0\])</sup> and 2<sup>-UInt(FPMR.LSCALE2\[5:0\])</sup>, respectively. `BF1CVTL2` and `BF2CVTL2` convert the elements from the upper half of the source vector while scaling the values by 2<sup>-UInt(FPMR.LSCALE\[5:0\])</sup> and 2<sup>-UInt(FPMR.LSCALE2\[5:0\])</sup>, respectively.

The 8-bit floating-point encoding format for `BF1CVTL` and `BF1CVTL2` is selected by <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr">FPMR</a>.F8S1. The 8-bit floating-point encoding format for `BF2CVTL` and `BF2CVTL2` is selected by <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr">FPMR</a>.F8S2.

###### Advanced SIMD

###### (FEAT_FP8)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aeb4?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aeb4" />

</div>

###### Encoding for the BF1CVTL{2} variant

Applies when `(size == '10')`

<div>

    BF1CVTL{2}  <Vd>.8H, <Vn>.<Ta>

</div>

###### Encoding for the BF2CVTL{2} variant

Applies when `(size == '11')`

<div>

    BF2CVTL{2}  <Vd>.8H, <Vn>.<Ta>

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_FP8) then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let part : integer = UInt(Q);
    let esize : integer{} = 8;
    let elements : integer{} = 64 DIV esize;
    let issrc2 : boolean = size == ‘11’;

</div>

###### Assembler Symbols

2  
<a href="" id="isa_bf12cvtl_advsimd_s_2_option">​</a>

Is the second and upper half specifier. If present, it causes the operation to be performed on the upper 64 bits of the registers holding the narrower elements, and is encoded in “Q”:

| **Q** | **2**       |
|-------|-------------|
| `0`   | `[absent]`  |
| `1`   | `[present]` |

<!-- -->

\<Vd\>  
<a href="" id="isa_bf12cvtl_advsimd_vd">​</a>

Is the name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Vn\>  
<a href="" id="isa_bf12cvtl_advsimd_vn">​</a>

Is the name of the SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Ta\>  
<a href="" id="isa_bf12cvtl_advsimd_ta_option__2">​</a>

Is an arrangement specifier, encoded in “Q”:

| **Q** | **\<Ta\>** |
|-------|------------|
| `0`   | `8B`       |
| `1`   | `16B`      |

###### Operation

<div>

    CheckFPMREnabled(); AArch64_CheckFPAdvSIMDEnabled();
    let operand : bits(64) = Vpart{64}(n, part);
    var result : bits(128);
    for e = 0 to elements-1 do
        let element : bits(esize) = GetElem{esize, 64}(operand, e);
        let converted : bits(2*esize) = FP8ConvertBF(element, issrc2, FPCR(), FPMR());
        result = SetElem{128, 2*esize}(result, e, converted);
    end;
    V{128}(d) = result;

</div>
