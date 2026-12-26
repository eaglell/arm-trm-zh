##### ​C7.2.88
FCVTN (half-precision to 8-bit floating-point)

##### C7.2.88 FCVTN (half-precision to 8-bit floating-point)

Half-precision convert to 8-bit floating-point (vector)

This instruction converts half-precision elements of the two source vectors to 8-bit floating-point while scaling the values by 2<sup>SInt(FPMR.NSCALE\[4:0\])</sup>, and places the in-order results in the 8-bit elements of the destination vector.

The 8-bit floating-point encoding format is selected by <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr">FPMR</a>.F8D.

###### Advanced SIMD

###### (FEAT_FP8)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aaa0?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aaa0" />

</div>

###### Encoding

<div>

    FCVTN  <Vd>.<Ta>, <Vn>.<Tb>, <Vm>.<Tb>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_FP8) then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rm);
    let datasize : integer{} = if Q == ‘1’ then 128 else 64;
    let esize : integer{} = 16;
    let elements : integer{} = datasize DIV esize;

</div>

###### Assembler Symbols

\<Vd\>  
<a href="" id="isa_fcvtn_advsimd_168_vd">​</a>

Is the name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Ta\>  
<a href="" id="isa_fcvtn_advsimd_168_ta_option__2">​</a>

Is an arrangement specifier, encoded in “Q”:

| **Q** | **\<Ta\>** |
|-------|------------|
| `0`   | `8B`       |
| `1`   | `16B`      |

<!-- -->

\<Vn\>  
<a href="" id="isa_fcvtn_advsimd_168_vn__2">​</a>

Is the name of the first SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Tb\>  
<a href="" id="isa_fcvtn_advsimd_168_tb_option__8">​</a>

Is an arrangement specifier, encoded in “Q”:

| **Q** | **\<Tb\>** |
|-------|------------|
| `0`   | `4H`       |
| `1`   | `8H`       |

<!-- -->

\<Vm\>  
<a href="" id="isa_fcvtn_advsimd_168_vm">​</a>

Is the name of the second SIMD&FP source register, encoded in the “Rm” field.

###### Operation

<div>

    CheckFPMREnabled(); AArch64_CheckFPAdvSIMDEnabled();
    let operand1 : bits(datasize) = V{datasize}(n);
    let operand2 : bits(datasize) = V{datasize}(m);
    var result : bits(datasize);
    for e = 0 to elements-1 do
        let op1elt : bits(esize) = GetElem{esize, datasize}(operand1, e);
        let op2elt : bits(esize) = GetElem{esize, datasize}(operand2, e);
        let converted1 : bits(8) = FPConvertFP8{8, esize}(op1elt, FPCR(), FPMR());
        let converted2 : bits(8) = FPConvertFP8{8, esize}(op2elt, FPCR(), FPMR());
        result = SetElem{datasize, 8}(result, 0*elements + e, converted1);
        result = SetElem{datasize, 8}(result, 1*elements + e, converted2);
    end;
    V{datasize}(d) = result;

</div>
