##### ​C7.2.150
FMLALLBB, FMLALLBT, FMLALLTB, FMLALLTT (vector)

##### C7.2.150 FMLALLBB, FMLALLBT, FMLALLTB, FMLALLTT (vector)

8-bit floating-point multiply-add to single-precision (vector)

This instruction multiplies the first (bottom bottom), second (bottom top), third (top bottom), or fourth (top top) 8-bit floating-point element in each 32-bit container of the first and second source vectors. The unrounded products are scaled by 2<sup>-UInt(FPMR.LSCALE)</sup>, before being added without intermediate rounding to the corresponding single-precision elements of the destination vector.

The 8-bit floating-point encoding format for the elements of the first source vector is selected by <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr">FPMR</a>.F8S1. The 8-bit floating-point encoding format for the elements of the second source vector is selected by <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr">FPMR</a>.F8S2.

###### Advanced SIMD

###### (FEAT_FP8FMA)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a095?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a095" />

</div>

###### Encoding for the FMLALLBB variant

Applies when `(Q == '0' && size == '00')`

<div>

    FMLALLBB  <Vd>.4S, <Vn>.16B, <Vm>.16B

</div>

###### Encoding for the FMLALLBT variant

Applies when `(Q == '0' && size == '01')`

<div>

    FMLALLBT  <Vd>.4S, <Vn>.16B, <Vm>.16B

</div>

###### Encoding for the FMLALLTB variant

Applies when `(Q == '1' && size == '00')`

<div>

    FMLALLTB  <Vd>.4S, <Vn>.16B, <Vm>.16B

</div>

###### Encoding for the FMLALLTT variant

Applies when `(Q == '1' && size == '01')`

<div>

    FMLALLTT  <Vd>.4S, <Vn>.16B, <Vm>.16B

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_FP8FMA) then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rm);
    let esize : integer{} = 32;
    let qsize : integer{} = esize DIV 4;
    let elements : integer = 128 DIV esize;
    let sel : integer = UInt(Q::size[0]);

</div>

###### Assembler Symbols

\<Vd\>  
<a href="" id="isa_fmlallbb_advsimd_vec_vd">​</a>

Is the name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Vn\>  
<a href="" id="isa_fmlallbb_advsimd_vec_vn__2">​</a>

Is the name of the first SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Vm\>  
<a href="" id="isa_fmlallbb_advsimd_vec_vm">​</a>

Is the name of the second SIMD&FP source register, encoded in the “Rm” field.

###### Operation

<div>

    CheckFPMREnabled(); AArch64_CheckFPAdvSIMDEnabled();
    let operand1 : bits(128) = V{128}(n);
    let operand2 : bits(128) = V{128}(m);
    let operand3 : bits(128) = V{128}(d);
    var result : bits(128);
    for e = 0 to elements-1 do
        let element1 : bits(qsize) = GetElem{qsize, 128}(operand1, 4 * e + sel);
        let element2 : bits(qsize) = GetElem{qsize, 128}(operand2, 4 * e + sel);
        let element3 : bits(esize) = GetElem{esize, 128}(operand3, e);
        let sum : bits(esize) = FP8MulAddFP{32}(element3, element1, element2, FPCR(), FPMR());
        result = SetElem{128, esize}(result, e, sum);
    end;
    V{128}(d) = result;

</div>
