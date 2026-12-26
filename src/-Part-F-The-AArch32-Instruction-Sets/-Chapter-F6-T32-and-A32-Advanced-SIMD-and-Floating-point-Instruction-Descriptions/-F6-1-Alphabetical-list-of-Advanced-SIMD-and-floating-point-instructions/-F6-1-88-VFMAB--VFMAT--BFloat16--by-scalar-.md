##### ​F6.1.88 VFMAB,
VFMAT (BFloat16, by scalar)

##### F6.1.88 VFMAB, VFMAT (BFloat16, by scalar)

BFloat16 floating-point widening multiply-add long (by scalar)

The BFloat16 floating-point widening multiply-add long instruction widens the even-numbered (bottom) or odd-numbered (top) 16-bit elements in the first source vector, and an indexed element in the second source vector from Bfloat16 to single-precision format. The instruction then multiplies and adds these values to the overlapping single-precision elements of the destination vector.

Unlike other BFloat16 multiplication instructions, this performs a fused multiply-add, without intermediate rounding that uses the Round to Nearest rounding mode and can generate a floating-point exception that causes cumulative exception bits in the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-55-FPSCR--Floating-Point-Status-and-Control-Register?lang=en#reg_aarch32_fpscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-55-FPSCR--Floating-Point-Status-and-Control-Register?lang=en#reg_aarch32_fpscr">FPSCR</a> to be set.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-88-VFMAB--VFMAT--BFloat16--by-scalar-?lang=en#isa_vfma_bfs_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-88-VFMAB--VFMAT--BFloat16--by-scalar-?lang=en#isa_vfma_bfs_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-88-VFMAB--VFMAT--BFloat16--by-scalar-?lang=en#isa_vfma_bfs_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-88-VFMAB--VFMAT--BFloat16--by-scalar-?lang=en#isa_vfma_bfs_iclass_t1">T1</a>).

###### A1

###### (FEAT_AA32BF16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89efa?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89efa" />

</div>

###### Encoding

<div>

    VFMA<bt>{<q>}.BF16  <Qd>, <Qn>, <Dm>[<index>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AA32BF16) then Undefined(); end;
    if Vd[0] == ‘1’ || Vn[0] == ‘1’ then Undefined(); end;
    let d : integer = UInt(D::Vd);
    let n : integer = UInt(N::Vn);
    let m : integer = UInt(Vm[2:0]);
    let i : integer = UInt(M::Vm[3]);
    let elements : integer = 128 DIV 32;
    let sel : integer = UInt(Q);

</div>

###### T1

###### (FEAT_AA32BF16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a182?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a182" />

</div>

###### Encoding

<div>

    VFMA<bt>{<q>}.BF16  <Qd>, <Qn>, <Dm>[<index>]

</div>

###### Decode for this encoding

<div>

    if InITBlock() then UnpredictableProcedure(); end;
    if !IsFeatureImplemented(FEAT_AA32BF16) then Undefined(); end;
    if Vd[0] == ‘1’ || Vn[0] == ‘1’ then Undefined(); end;
    let d : integer = UInt(D::Vd);
    let n : integer = UInt(N::Vn);
    let m : integer = UInt(Vm[2:0]);
    let i : integer = UInt(M::Vm[3]);
    let elements : integer = 128 DIV 32;
    let sel : integer = UInt(Q);

</div>

###### Assembler Symbols

\<bt\>  
<a href="" id="isa_vfma_bfs_bt_option">​</a>

Is the bottom or top element specifier, encoded in “Q”:

| **Q** | **\<bt\>** |
|-------|------------|
| `0`   | `B`        |
| `1`   | `T`        |

<!-- -->

\<q\>  
<a href="" id="isa_vfma_bfs_qw_option">​</a> <a href="" id="isa_vfma_bfs_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Qd\>  
<a href="" id="isa_vfma_bfs_d_vd__4">​</a>

Is the 128-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field as \<Qd\>\*2.

<!-- -->

\<Qn\>  
<a href="" id="isa_vfma_bfs_n_vn__2">​</a>

Is the 128-bit name of the first SIMD&FP source register, encoded in the “N:Vn” field as \<Qn\>\*2.

<!-- -->

\<Dm\>  
<a href="" id="isa_vfma_bfs_dm__5">​</a>

Is the 64-bit name of the second SIMD&FP source register, encoded in the “Vm\<2:0\>” field.

<!-- -->

\<index\>  
<a href="" id="isa_vfma_bfs_index__33">​</a>

Is the element index in the range 0 to 3, encoded in the “M:Vm\<3\>” field.

###### Operation

<div>

    CheckAdvSIMDEnabled();
    let fpcr : FPCR_Type = StandardFPCR();
    let operand1 : bits(128) = Q(n>>1);
    let operand2 : bits(64) = D(m);
    let operand3 : bits(128) = Q(d>>1);
    var result : bits(128);
    let element2 : bits(32) = GetElem{16, 64}(operand2, i) :: Zeros{16};
    for e = 0 to elements-1 do
        let element1 : bits(32) = GetElem{16, 128}(operand1, 2 * e + sel) :: Zeros{16};
        let addend : bits(32) = GetElem{32, 128}(operand3, e);
        let res : bits(32) = FPMulAdd{32}(addend, element1, element2, fpcr);
        result = SetElem{128, 32}(result, e, res);
    end;
    Q(d>>1) = result;

</div>
