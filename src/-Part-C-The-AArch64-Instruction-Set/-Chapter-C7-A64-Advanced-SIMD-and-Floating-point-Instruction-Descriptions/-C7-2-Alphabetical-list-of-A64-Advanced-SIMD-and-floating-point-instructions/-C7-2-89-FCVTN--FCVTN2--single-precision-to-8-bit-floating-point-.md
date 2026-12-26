##### ​C7.2.89
FCVTN, FCVTN2 (single-precision to 8-bit floating-point)

##### C7.2.89 FCVTN, FCVTN2 (single-precision to 8-bit floating-point)

Single-precision convert to 8-bit floating-point (vector)

This instruction converts each single-precision element of the two source vectors to 8-bit floating-point while scaling the value by 2<sup>SInt(FPMR.NSCALE)</sup>, and places the in-order results in the 8-bit elements of the lower or upper half of the destination vector. `FCVTN` writes the results to the lower half of the destination vector and clears the upper half. `FCVTN2` writes the results to the upper half of the destination vector without affecting the other bits of the vector.

The 8-bit floating-point encoding format is selected by <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr">FPMR</a>.F8D.

###### Advanced SIMD

###### (FEAT_FP8)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa94?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa94" />

</div>

###### Encoding

<div>

    FCVTN{2}  <Vd>.<Ta>, <Vn>.4S, <Vm>.4S

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_FP8) then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rm);
    let part : integer = UInt(Q);
    let esize : integer{} = 32;
    let elements : integer{} = 128 DIV esize;

</div>

###### Assembler Symbols

2  
<a href="" id="isa_fcvtn_advsimd_328_s_2_option">​</a>

Is the second and upper half specifier. If present, it causes the operation to be performed on the upper 64 bits of the registers holding the narrower elements, and is encoded in “Q”:

| **Q** | **2**       |
|-------|-------------|
| `0`   | `[absent]`  |
| `1`   | `[present]` |

<!-- -->

\<Vd\>  
<a href="" id="isa_fcvtn_advsimd_328_vd">​</a>

Is the name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Ta\>  
<a href="" id="isa_fcvtn_advsimd_328_ta_option__2">​</a>

Is an arrangement specifier, encoded in “Q”:

| **Q** | **\<Ta\>** |
|-------|------------|
| `0`   | `8B`       |
| `1`   | `16B`      |

<!-- -->

\<Vn\>  
<a href="" id="isa_fcvtn_advsimd_328_vn__2">​</a>

Is the name of the first SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Vm\>  
<a href="" id="isa_fcvtn_advsimd_328_vm">​</a>

Is the name of the second SIMD&FP source register, encoded in the “Rm” field.

###### Operation

<div>

    CheckFPMREnabled(); AArch64_CheckFPAdvSIMDEnabled();
    let operand1 : bits(128) = V{128}(n);
    let operand2 : bits(128) = V{128}(m);
    var result : bits(64);
    for e = 0 to elements-1 do
        let op1elt : bits(esize) = GetElem{esize, 128}(operand1, e);
        let op2elt : bits(esize) = GetElem{esize, 128}(operand2, e);
        let converted1 : bits(8) = FPConvertFP8{8, esize}(op1elt, FPCR(), FPMR());
        let converted2 : bits(8) = FPConvertFP8{8, esize}(op2elt, FPCR(), FPMR());
        result = SetElem{64, 8}(result, 0*elements + e, converted1);
        result = SetElem{64, 8}(result, 1*elements + e, converted2);
    end;
    Vpart{64}(d, part) = result;

</div>
