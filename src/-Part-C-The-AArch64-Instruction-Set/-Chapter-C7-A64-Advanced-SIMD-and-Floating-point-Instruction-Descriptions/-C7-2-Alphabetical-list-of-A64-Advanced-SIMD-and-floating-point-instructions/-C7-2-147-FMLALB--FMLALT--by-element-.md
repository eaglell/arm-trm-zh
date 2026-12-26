##### ​C7.2.147
FMLALB, FMLALT (by element)

##### C7.2.147 FMLALB, FMLALT (by element)

8-bit floating-point multiply-add to half-precision (vector, by element)

This instruction multiplies the even-numbered or odd-numbered 8-bit floating-point elements of the first source vector by the indexed 8-bit floating-point element of the second source vector. The unrounded products are scaled by 2<sup>-UInt(FPMR.LSCALE\[3:0\])</sup>, before being added without intermediate rounding to the corresponding half-precision elements of the destination vector.

The 8-bit floating-point encoding format for the elements of the first source vector is selected by <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr">FPMR</a>.F8S1. The 8-bit floating-point encoding format for the elements of the second source vector is selected by <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr">FPMR</a>.F8S2.

###### Advanced SIMD

###### (FEAT_FP8FMA)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89ffe?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89ffe" />

</div>

###### Encoding for the FMLALB variant

Applies when `(Q == '0')`

<div>

    FMLALB  <Vd>.8H, <Vn>.16B, <Vm>.B[<index>]

</div>

###### Encoding for the FMLALT variant

Applies when `(Q == '1')`

<div>

    FMLALT  <Vd>.8H, <Vn>.16B, <Vm>.B[<index>]

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_FP8FMA) then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(‘00’::Rm[2:0]);
    let index : integer{} = UInt(H::L::M::Rm[3]);
    let esize : integer{} = 16;
    let hsize : integer{} = esize DIV 2;
    let elements : integer{} = 128 DIV esize;
    let sel : integer{} = UInt(Q);

</div>

###### Assembler Symbols

\<Vd\>  
<a href="" id="isa_fmlalb_advsimd_elem_vd">​</a>

Is the name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Vn\>  
<a href="" id="isa_fmlalb_advsimd_elem_vn__2">​</a>

Is the name of the first SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Vm\>  
<a href="" id="isa_fmlalb_advsimd_elem_vm__6">​</a>

Is the name of the second SIMD&FP source register, in the range V0 to V7, encoded in the “Rm\<2:0\>” field.

<!-- -->

\<index\>  
<a href="" id="isa_fmlalb_advsimd_elem_index__15">​</a>

Is the element index, in the range 0 to 15, encoded in the “H:L:M:Rm\<3\>” fields.

###### Operation

<div>

    CheckFPMREnabled(); AArch64_CheckFPAdvSIMDEnabled();
    let operand1 : bits(128) = V{128}(n);
    let operand2 : bits(128) = V{128}(m);
    let operand3 : bits(128) = V{128}(d);
    var result : bits(128);
    for e = 0 to elements-1 do
        let element1 : bits(hsize) = GetElem{hsize, 128}(operand1, 2 * e + sel);
        let element2 : bits(hsize) = GetElem{hsize, 128}(operand2, index);
        let element3 : bits(esize) = GetElem{esize, 128}(operand3, e);
        let sum : bits(esize) = FP8MulAddFP{esize}(element3, element1, element2, FPCR(), FPMR());
        result = SetElem{128, esize}(result, e, sum);
    end;
    V{128}(d) = result;

</div>
