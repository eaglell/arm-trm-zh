##### ​F6.1.134 VMOV (immediate)

##### F6.1.134 VMOV (immediate)

Copy immediate value to a SIMD&FP register places an immediate constant into every element of the destination register.

Depending on settings in the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr">CPACR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr">NSACR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr">HCPTR</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-54-FPEXC--Floating-Point-Exception-Control-register?lang=en#reg_aarch32_fpexc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-54-FPEXC--Floating-Point-Exception-Control-register?lang=en#reg_aarch32_fpexc">FPEXC</a> registers, and the Security state and PE mode in which the instruction is executed, an attempt to execute the instruction might be <span class="small">UNDEFINED</span>, or trapped to Hyp mode. For more information, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff">Enabling Advanced SIMD and floating-point support</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-134-VMOV--immediate-?lang=en#isa_vmov_i_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-134-VMOV--immediate-?lang=en#isa_vmov_i_iclass_a1">A1</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-134-VMOV--immediate-?lang=en#isa_vmov_i_iclass_a2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-134-VMOV--immediate-?lang=en#isa_vmov_i_iclass_a2">A2</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-134-VMOV--immediate-?lang=en#isa_vmov_i_iclass_a3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-134-VMOV--immediate-?lang=en#isa_vmov_i_iclass_a3">A3</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-134-VMOV--immediate-?lang=en#isa_vmov_i_iclass_a4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-134-VMOV--immediate-?lang=en#isa_vmov_i_iclass_a4">A4</a>, and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-134-VMOV--immediate-?lang=en#isa_vmov_i_iclass_a5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-134-VMOV--immediate-?lang=en#isa_vmov_i_iclass_a5">A5</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-134-VMOV--immediate-?lang=en#isa_vmov_i_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-134-VMOV--immediate-?lang=en#isa_vmov_i_iclass_t1">T1</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-134-VMOV--immediate-?lang=en#isa_vmov_i_iclass_t2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-134-VMOV--immediate-?lang=en#isa_vmov_i_iclass_t2">T2</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-134-VMOV--immediate-?lang=en#isa_vmov_i_iclass_t3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-134-VMOV--immediate-?lang=en#isa_vmov_i_iclass_t3">T3</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-134-VMOV--immediate-?lang=en#isa_vmov_i_iclass_t4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-134-VMOV--immediate-?lang=en#isa_vmov_i_iclass_t4">T4</a>, and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-134-VMOV--immediate-?lang=en#isa_vmov_i_iclass_t5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-134-VMOV--immediate-?lang=en#isa_vmov_i_iclass_t5">T5</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed898db?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed898db" />

</div>

###### Encoding for the 64-bit SIMD vector variant

Applies when `(Q == '0')`

<div>

    VMOV{<c>}{<q>}.I32  <Dd>, #<imm>

</div>

###### Encoding for the 128-bit SIMD vector variant

Applies when `(Q == '1')`

<div>

    VMOV{<c>}{<q>}.I32  <Qd>, #<imm>

</div>

###### Decode for all variants of this encoding

<div>

    if op == ‘0’ && cmode[0] == ‘1’ && cmode[3:2] != ‘11’ then See(“VORR (immediate)”); end;
    if op == ‘1’ && cmode != ‘1110’ then See(“Related encodings”); end;
    if Q == ‘1’ && Vd[0] == ‘1’ then Undefined(); end;
    let advsimd : boolean = TRUE;
    let esize : integer{} = 64;
    let imm : bits(esize) = AdvSIMDExpandImm(op, cmode, i::imm3::imm4);
    let d : integer = UInt(D::Vd);
    let regs : integer = if Q == ‘0’ then 1 else 2;

</div>

###### A2

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f6a?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f6a" />

</div>

###### Encoding for the Half-precision scalar variant

(FEAT_FP16) Applies when `(size == '01')`

<div>

    VMOV{<c>}{<q>}.F16  <Sd>, #<imm>

</div>

###### Encoding for the Single-precision scalar variant

Applies when `(size == '10')`

<div>

    VMOV{<c>}{<q>}.F32  <Sd>, #<imm>

</div>

###### Encoding for the Double-precision scalar variant

Applies when `(size == '11')`

<div>

    VMOV{<c>}{<q>}.F64  <Dd>, #<imm>

</div>

###### Decode for all variants of this encoding

<div>

    if FPSCR().Len != ‘000’ || FPSCR().Stride != ‘00’ then Undefined(); end;
    if size == ‘00’ || (size == ‘01’ && !IsFeatureImplemented(FEAT_FP16)) then Undefined(); end;
    if size == ‘01’ && cond != ‘1110’ then UnpredictableProcedure(); end;
    let esize : integer{} = 8 << UInt(size);
    let imm : bits(esize) = VFPExpandImm{esize}(imm4H::imm4L);
    let advsimd : boolean = FALSE;
    let d : integer = if size == ‘11’ then UInt(D::Vd) else UInt(Vd::D);
    let regs : integer = if size == ‘11’ then 1 else 0;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `size == '01' && cond != '1110'`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as if it passes the Condition code check.

- The instruction executes as NOP. This means it behaves as if it fails the Condition code check.

###### A3

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89906?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89906" />

</div>

###### Encoding for the 64-bit SIMD vector variant

Applies when `(Q == '0')`

<div>

    VMOV{<c>}{<q>}.I16  <Dd>, #<imm>

</div>

###### Encoding for the 128-bit SIMD vector variant

Applies when `(Q == '1')`

<div>

    VMOV{<c>}{<q>}.I16  <Qd>, #<imm>

</div>

###### Decode for all variants of this encoding

<div>

    if op == ‘0’ && cmode[0] == ‘1’ && cmode[3:2] != ‘11’ then See(“VORR (immediate)”); end;
    if op == ‘1’ && cmode != ‘1110’ then See(“Related encodings”); end;
    if Q == ‘1’ && Vd[0] == ‘1’ then Undefined(); end;
    let advsimd : boolean = TRUE;
    let esize : integer{} = 64;
    let imm : bits(esize) = AdvSIMDExpandImm(op, cmode, i::imm3::imm4);
    let d : integer = UInt(D::Vd);
    let regs : integer = if Q == ‘0’ then 1 else 2;

</div>

###### A4

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a4f3?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a4f3" />

</div>

###### Encoding for the 64-bit SIMD vector variant

Applies when `(Q == '0')`

<div>

    VMOV{<c>}{<q>}.<dt>  <Dd>, #<imm>

</div>

###### Encoding for the 128-bit SIMD vector variant

Applies when `(Q == '1')`

<div>

    VMOV{<c>}{<q>}.<dt>  <Qd>, #<imm>

</div>

###### Decode for all variants of this encoding

<div>

    if op == ‘0’ && cmode[0] == ‘1’ && cmode[3:2] != ‘11’ then See(“VORR (immediate)”); end;
    if op == ‘1’ && cmode != ‘1110’ then See(“Related encodings”); end;
    if Q == ‘1’ && Vd[0] == ‘1’ then Undefined(); end;
    let advsimd : boolean = TRUE;
    let esize : integer{} = 64;
    let imm : bits(esize) = AdvSIMDExpandImm(op, cmode, i::imm3::imm4);
    let d : integer = UInt(D::Vd);
    let regs : integer = if Q == ‘0’ then 1 else 2;

</div>

###### A5

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f26?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f26" />

</div>

###### Encoding for the 64-bit SIMD vector variant

Applies when `(Q == '0')`

<div>

    VMOV{<c>}{<q>}.I64  <Dd>, #<imm>

</div>

###### Encoding for the 128-bit SIMD vector variant

Applies when `(Q == '1')`

<div>

    VMOV{<c>}{<q>}.I64  <Qd>, #<imm>

</div>

###### Decode for all variants of this encoding

<div>

    if op == ‘0’ && cmode[0] == ‘1’ && cmode[3:2] != ‘11’ then See(“VORR (immediate)”); end;
    if op == ‘1’ && cmode != ‘1110’ then See(“Related encodings”); end;
    if Q == ‘1’ && Vd[0] == ‘1’ then Undefined(); end;
    let advsimd : boolean = TRUE;
    let esize : integer{} = 64;
    let imm : bits(esize) = AdvSIMDExpandImm(op, cmode, i::imm3::imm4);
    let d : integer = UInt(D::Vd);
    let regs : integer = if Q == ‘0’ then 1 else 2;

</div>

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a50e?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a50e" />

</div>

###### Encoding for the 64-bit SIMD vector variant

Applies when `(Q == '0')`

<div>

    VMOV{<c>}{<q>}.I32  <Dd>, #<imm>

</div>

###### Encoding for the 128-bit SIMD vector variant

Applies when `(Q == '1')`

<div>

    VMOV{<c>}{<q>}.I32  <Qd>, #<imm>

</div>

###### Decode for all variants of this encoding

<div>

    if op == ‘0’ && cmode[0] == ‘1’ && cmode[3:2] != ‘11’ then See(“VORR (immediate)”); end;
    if op == ‘1’ && cmode != ‘1110’ then See(“Related encodings”); end;
    if Q == ‘1’ && Vd[0] == ‘1’ then Undefined(); end;
    let advsimd : boolean = TRUE;
    let esize : integer{} = 64;
    let imm : bits(esize) = AdvSIMDExpandImm(op, cmode, i::imm3::imm4);
    let d : integer = UInt(D::Vd);
    let regs : integer = if Q == ‘0’ then 1 else 2;

</div>

###### T2

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89ee6?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89ee6" />

</div>

###### Encoding for the Half-precision scalar variant

(FEAT_FP16) Applies when `(size == '01')`

<div>

    VMOV{<c>}{<q>}.F16  <Sd>, #<imm>

</div>

###### Encoding for the Single-precision scalar variant

Applies when `(size == '10')`

<div>

    VMOV{<c>}{<q>}.F32  <Sd>, #<imm>

</div>

###### Encoding for the Double-precision scalar variant

Applies when `(size == '11')`

<div>

    VMOV{<c>}{<q>}.F64  <Dd>, #<imm>

</div>

###### Decode for all variants of this encoding

<div>

    if FPSCR().Len != ‘000’ || FPSCR().Stride != ‘00’ then Undefined(); end;
    if size == ‘00’ || (size == ‘01’ && !IsFeatureImplemented(FEAT_FP16)) then Undefined(); end;
    if size == ‘01’ && InITBlock()  then UnpredictableProcedure(); end;
    let esize : integer{} = 8 << UInt(size);
    let imm : bits(esize) = VFPExpandImm{esize}(imm4H::imm4L);
    let advsimd : boolean = FALSE;
    let d : integer = if size == ‘11’ then UInt(D::Vd) else UInt(Vd::D);
    let regs : integer = if size == ‘11’ then 1 else 0;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `size == '01' && InITBlock()`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as if it passes the Condition code check.

- The instruction executes as NOP. This means it behaves as if it fails the Condition code check.

###### T3

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b0e2?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b0e2" />

</div>

###### Encoding for the 64-bit SIMD vector variant

Applies when `(Q == '0')`

<div>

    VMOV{<c>}{<q>}.I16  <Dd>, #<imm>

</div>

###### Encoding for the 128-bit SIMD vector variant

Applies when `(Q == '1')`

<div>

    VMOV{<c>}{<q>}.I16  <Qd>, #<imm>

</div>

###### Decode for all variants of this encoding

<div>

    if op == ‘0’ && cmode[0] == ‘1’ && cmode[3:2] != ‘11’ then See(“VORR (immediate)”); end;
    if op == ‘1’ && cmode != ‘1110’ then See(“Related encodings”); end;
    if Q == ‘1’ && Vd[0] == ‘1’ then Undefined(); end;
    let advsimd : boolean = TRUE;
    let esize : integer{} = 64;
    let imm : bits(esize) = AdvSIMDExpandImm(op, cmode, i::imm3::imm4);
    let d : integer = UInt(D::Vd);
    let regs : integer = if Q == ‘0’ then 1 else 2;

</div>

###### T4

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a8cc?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a8cc" />

</div>

###### Encoding for the 64-bit SIMD vector variant

Applies when `(Q == '0')`

<div>

    VMOV{<c>}{<q>}.<dt>  <Dd>, #<imm>

</div>

###### Encoding for the 128-bit SIMD vector variant

Applies when `(Q == '1')`

<div>

    VMOV{<c>}{<q>}.<dt>  <Qd>, #<imm>

</div>

###### Decode for all variants of this encoding

<div>

    if op == ‘0’ && cmode[0] == ‘1’ && cmode[3:2] != ‘11’ then See(“VORR (immediate)”); end;
    if op == ‘1’ && cmode != ‘1110’ then See(“Related encodings”); end;
    if Q == ‘1’ && Vd[0] == ‘1’ then Undefined(); end;
    let advsimd : boolean = TRUE;
    let esize : integer{} = 64;
    let imm : bits(esize) = AdvSIMDExpandImm(op, cmode, i::imm3::imm4);
    let d : integer = UInt(D::Vd);
    let regs : integer = if Q == ‘0’ then 1 else 2;

</div>

###### T5

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa9e?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa9e" />

</div>

###### Encoding for the 64-bit SIMD vector variant

Applies when `(Q == '0')`

<div>

    VMOV{<c>}{<q>}.I64  <Dd>, #<imm>

</div>

###### Encoding for the 128-bit SIMD vector variant

Applies when `(Q == '1')`

<div>

    VMOV{<c>}{<q>}.I64  <Qd>, #<imm>

</div>

###### Decode for all variants of this encoding

<div>

    if op == ‘0’ && cmode[0] == ‘1’ && cmode[3:2] != ‘11’ then See(“VORR (immediate)”); end;
    if op == ‘1’ && cmode != ‘1110’ then See(“Related encodings”); end;
    if Q == ‘1’ && Vd[0] == ‘1’ then Undefined(); end;
    let advsimd : boolean = TRUE;
    let esize : integer{} = 64;
    let imm : bits(esize) = AdvSIMDExpandImm(op, cmode, i::imm3::imm4);
    let d : integer = UInt(D::Vd);
    let regs : integer = if Q == ‘0’ then 1 else 2;

</div>

Related encodings: See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding/-F3-1-T32-instruction-set-encoding/-F3-1-10-Advanced-SIMD-shifts-and-immediate-generation?lang=en#t32_encoding_index_simd_1r_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding/-F3-1-T32-instruction-set-encoding/-F3-1-10-Advanced-SIMD-shifts-and-immediate-generation?lang=en#t32_encoding_index_simd_1r_imm">Advanced SIMD one register and modified immediate</a> for the T32 instruction set, or <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F4-A32-Instruction-Set-Encoding/-F4-1-A32-instruction-set-encoding/-F4-1-22-Advanced-SIMD-shifts-and-immediate-generation?lang=en#a32_encoding_index_simd1reg_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F4-A32-Instruction-Set-Encoding/-F4-1-A32-instruction-set-encoding/-F4-1-22-Advanced-SIMD-shifts-and-immediate-generation?lang=en#a32_encoding_index_simd1reg_imm">Advanced SIMD one register and modified immediate</a> for the A32 instruction set.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_vmov_i_al_option__3">​</a>

For the “A1”, “A3”, “A4”, and “A5” variants: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>. This encoding must be unconditional.

<a href="" id="isa_vmov_i_c__4">​</a> <a href="" id="isa_vmov_i_al_option__6">​</a>

For the “A2”, “T1”, “T2”, “T3”, “T4”, and “T5” variants: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_vmov_i_qw_option">​</a> <a href="" id="isa_vmov_i_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Dd\>  
<a href="" id="isa_vmov_i_d_vd">​</a>

Is the 64-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field.

<!-- -->

\<imm\>  
<a href="" id="isa_vmov_i_imm__113">​</a>

For the “A1”, “A3”, “A4”, “A5”, “T1”, “T3”, “T4”, and “T5” variants: is a constant of the specified type that is replicated to fill the destination register. For details of the range of constants available and the encoding of `<imm>`, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-7-General-information-about-the-T32-and-A32-instruction-descriptions/-F1-7-7-Modified-immediate-constants-in-T32-and-A32-instructions?lang=en#cjaidjdj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-7-General-information-about-the-T32-and-A32-instruction-descriptions/-F1-7-7-Modified-immediate-constants-in-T32-and-A32-instructions?lang=en#cjaidjdj">Modified immediate constants in T32 and A32 Advanced SIMD instructions</a>.

<a href="" id="isa_vmov_i_imm__95">​</a>

For the “A2” and “T2” variants: is a signed floating-point constant with 3-bit exponent and normalized 4 bits of precision, encoded in “imm4H:imm4L”. For details of the range of constants available and the encoding of `<imm>`, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-7-General-information-about-the-T32-and-A32-instruction-descriptions/-F1-7-7-Modified-immediate-constants-in-T32-and-A32-instructions?lang=en#cjajbhcg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-7-General-information-about-the-T32-and-A32-instruction-descriptions/-F1-7-7-Modified-immediate-constants-in-T32-and-A32-instructions?lang=en#cjajbhcg">Modified immediate constants in T32 and A32 floating-point instructions</a>.

<!-- -->

\<Qd\>  
<a href="" id="isa_vmov_i_d_vd__4">​</a>

Is the 128-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field as \<Qd\>\*2.

<!-- -->

\<Sd\>  
<a href="" id="isa_vmov_i_vd_d">​</a>

Is the 32-bit name of the SIMD&FP destination register, encoded in the “Vd:D” field.

<!-- -->

\<dt\>  
<a href="" id="isa_vmov_i_dt_option__42">​</a>

The data type, encoded in “cmode”:

| **cmode** | **\<dt\>** |
|-----------|------------|
| `110x`    | `I32`      |
| `1110`    | `I8`       |
| `1111`    | `F32`      |

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        CheckAdvSIMDOrVFPEnabled(TRUE, advsimd);
        if esize <= 32 then
            S(d) = ZeroExtend{32}(imm);
        else
            for r = 0 to regs-1 do
                D(d+r) = ZeroExtend{64}(imm);
            end;
        end;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
