##### ​F6.1.93 VFMSL
(by scalar)

##### F6.1.93 VFMSL (by scalar)

Vector Floating-point Multiply-Subtract Long from accumulator (by scalar). This instruction multiplies the negated vector elements in the first source SIMD&FP register by the specified value in the second source SIMD&FP register, and accumulates the product to the corresponding vector element of the destination SIMD&FP register. The instruction does not round the result of the multiply before the accumulation.

Depending on settings in the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr">CPACR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr">NSACR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr">HCPTR</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-54-FPEXC--Floating-Point-Exception-Control-register?lang=en#reg_aarch32_fpexc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-54-FPEXC--Floating-Point-Exception-Control-register?lang=en#reg_aarch32_fpexc">FPEXC</a> registers, and the Security state and PE mode in which the instruction is executed, an attempt to execute the instruction might be <span class="small">UNDEFINED</span>, or trapped to Hyp mode. For more information, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff">Enabling Advanced SIMD and floating-point support</a>.

In Armv8.2 and Armv8.3, this is an <span class="small">OPTIONAL</span> instruction. From Armv8.4 it is mandatory for all implementations to support it.

> #### Note
>
> <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-92-ID-ISAR6--Instruction-Set-Attribute-Register-6?lang=en#reg_aarch32_id_isar6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-92-ID-ISAR6--Instruction-Set-Attribute-Register-6?lang=en#reg_aarch32_id_isar6">ID_ISAR6</a>.FHM indicates whether this instruction is supported.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-93-VFMSL--by-scalar-?lang=en#isa_vfmsl_s_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-93-VFMSL--by-scalar-?lang=en#isa_vfmsl_s_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-93-VFMSL--by-scalar-?lang=en#isa_vfmsl_s_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-93-VFMSL--by-scalar-?lang=en#isa_vfmsl_s_iclass_t1">T1</a>).

###### A1

###### (FEAT_FHM)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b04d?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b04d" />

</div>

###### Encoding for the 64-bit SIMD vector variant

Applies when `(Q == '0')`

<div>

    VFMSL{<q>}.F16  <Dd>, <Sn>, <Sm>[<index>]

</div>

###### Encoding for the 128-bit SIMD vector variant

Applies when `(Q == '1')`

<div>

    VFMSL{<q>}.F16  <Qd>, <Dn>, <Dm>[<index>]

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_FHM) then Undefined(); end;
    if Q == ‘1’ && Vd[0] == ‘1’ then Undefined(); end;
    let d : integer = UInt(D::Vd);
    let n : integer = if Q == ‘1’ then UInt(N::Vn) else UInt(Vn::N);
    let m : integer = if Q == ‘1’ then UInt(Vm[2:0]) else UInt(Vm[2:0]::M);
    let index : integer = if Q == ‘1’ then UInt(M::Vm[3]) else UInt(Vm[3]);
    let esize : integer{} = 32;
    let datasize : integer{} = 32 << UInt(Q);
    let sub_op : boolean = S == ‘1’;
    let regs : integer = if Q == ‘0’ then 1 else 2;

</div>

###### T1

###### (FEAT_FHM)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ae32?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ae32" />

</div>

###### Encoding for the 64-bit SIMD vector variant

Applies when `(Q == '0')`

<div>

    VFMSL{<q>}.F16  <Dd>, <Sn>, <Sm>[<index>]

</div>

###### Encoding for the 128-bit SIMD vector variant

Applies when `(Q == '1')`

<div>

    VFMSL{<q>}.F16  <Qd>, <Dn>, <Dm>[<index>]

</div>

###### Decode for all variants of this encoding

<div>

    if InITBlock() then UnpredictableProcedure(); end;
    if !IsFeatureImplemented(FEAT_FHM) then Undefined(); end;
    if Q == ‘1’ && Vd[0] == ‘1’ then Undefined(); end;
    let d : integer = UInt(D::Vd);
    let n : integer = if Q == ‘1’ then UInt(N::Vn) else UInt(Vn::N);
    let m : integer = if Q == ‘1’ then UInt(Vm[2:0]) else UInt(Vm[2:0]::M);
    let index : integer = if Q == ‘1’ then UInt(M::Vm[3]) else UInt(Vm[3]);
    let esize : integer{} = 32;
    let datasize : integer{} = 32 << UInt(Q);
    let sub_op : boolean = S == ‘1’;
    let regs : integer = if Q == ‘0’ then 1 else 2;

</div>

###### Assembler Symbols

\<q\>  
<a href="" id="isa_vfmsl_s_qw_option">​</a> <a href="" id="isa_vfmsl_s_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Dd\>  
<a href="" id="isa_vfmsl_s_d_vd">​</a>

Is the 64-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field.

<!-- -->

\<Sn\>  
<a href="" id="isa_vfmsl_s_vn_n">​</a>

Is the 32-bit name of the first SIMD&FP source register, encoded in the “Vn:N” field.

<!-- -->

\<Sm\>  
<a href="" id="isa_vfmsl_s_vm_m__4">​</a>

Is the 32-bit name of the second SIMD&FP source register, encoded in the “Vm\<2:0\>:M” field.

<!-- -->

\<index\>  
<a href="" id="isa_vfmsl_s_index__14">​</a>

For the “A1 64-bit SIMD vector” and “T1 64-bit SIMD vector” variants: is the element index in the range 0 to 1, encoded in the “Vm\<3\>” field.

<a href="" id="isa_vfmsl_s_index__11">​</a>

For the “A1 128-bit SIMD vector” and “T1 128-bit SIMD vector” variants: is the element index in the range 0 to 3, encoded in the “M:Vm\<3\>” field.

<!-- -->

\<Qd\>  
<a href="" id="isa_vfmsl_s_d_vd__4">​</a>

Is the 128-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field as \<Qd\>\*2.

<!-- -->

\<Dn\>  
<a href="" id="isa_vfmsl_s_n_vn">​</a>

Is the 64-bit name of the first SIMD&FP source register, encoded in the “N:Vn” field.

<!-- -->

\<Dm\>  
<a href="" id="isa_vfmsl_s_dm__5">​</a>

Is the 64-bit name of the second SIMD&FP source register, encoded in the “Vm\<2:0\>” field.

###### Operation

<div>

    CheckAdvSIMDEnabled();
    var operand1 : bits(datasize) ;
    var operand2 : bits(datasize) ;
    var operand3 : bits(64);
    var result : bits(64);
    var element1 : bits(esize DIV 2);
    var element2 : bits(esize DIV 2);
    let fpcr : FPCR_Type = StandardFPCR();
    if Q==‘0’ then
        operand1 = S(n)[datasize-1:0];
        operand2 = S(m)[datasize-1:0];
    else
        operand1 = D(n)[datasize-1:0];
        operand2 = D(m)[datasize-1:0];
    end;
    element2 = GetElem{esize DIV 2, datasize}(operand2, index);
    for r = 0 to regs-1 do
        operand3 = D(d+r);
        for e = 0 to 1 do
            element1 = GetElem{esize DIV 2, datasize}(operand1, 2*r+e);
            if sub_op then element1 = FPNeg{esize DIV 2}(element1, fpcr); end;
            let element3 : bits(esize) = GetElem{esize, 64}(operand3, e);
            let res : bits(esize) = FPMulAddH(element3, element1, element2, fpcr);
            result = SetElem{64, esize}(result, e, res);
        end;
        D(d+r) = result;
    end;

</div>
