##### ​C7.2.234
LDR (immediate, SIMD&FP)

##### C7.2.234 LDR (immediate, SIMD&FP)

Load SIMD&FP register (immediate offset)

This instruction loads an element from memory, and writes the result as a scalar to the SIMD&FP register. The address that is used for the load is calculated from a base register value, a signed immediate offset, and an optional offset that is a multiple of the element size.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

This instruction is legal in Streaming SVE mode.

It has encodings from 3 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-234-LDR--immediate--SIMD-FP-?lang=en#isa_ldr_imm_fpsimd_iclass_post_index" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-234-LDR--immediate--SIMD-FP-?lang=en#isa_ldr_imm_fpsimd_iclass_post_index">Post-index</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-234-LDR--immediate--SIMD-FP-?lang=en#isa_ldr_imm_fpsimd_iclass_pre_index" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-234-LDR--immediate--SIMD-FP-?lang=en#isa_ldr_imm_fpsimd_iclass_pre_index">Pre-index</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-234-LDR--immediate--SIMD-FP-?lang=en#isa_ldr_imm_fpsimd_iclass_unsigned_offset" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-234-LDR--immediate--SIMD-FP-?lang=en#isa_ldr_imm_fpsimd_iclass_unsigned_offset">Unsigned offset</a>

###### Post-index

###### (FEAT_FP)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8af55?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8af55" />

</div>

###### Encoding for the 8-bit variant

Applies when `(size == '00' && opc == '01')`

<div>

    LDR  <Bt>, [<Xn|SP>], #<simm>

</div>

###### Encoding for the 16-bit variant

Applies when `(size == '01' && opc == '01')`

<div>

    LDR  <Ht>, [<Xn|SP>], #<simm>

</div>

###### Encoding for the 32-bit variant

Applies when `(size == '10' && opc == '01')`

<div>

    LDR  <St>, [<Xn|SP>], #<simm>

</div>

###### Encoding for the 64-bit variant

Applies when `(size == '11' && opc == '01')`

<div>

    LDR  <Dt>, [<Xn|SP>], #<simm>

</div>

###### Encoding for the 128-bit variant

Applies when `(size == '00' && opc == '11')`

<div>

    LDR  <Qt>, [<Xn|SP>], #<simm>

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_FP) then EndOfDecode(Decode_UNDEF); end;
    if opc[1] == ‘1’ && size != ‘00’ then EndOfDecode(Decode_UNDEF); end;
    let scale : integer{} = if opc[1] == ‘1’ then 4 else UInt(size);
    let wback : boolean = TRUE;
    let postindex : boolean = TRUE;
    let offset : bits(64) = SignExtend{64}(imm9);

</div>

###### Pre-index

###### (FEAT_FP)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89a86?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89a86" />

</div>

###### Encoding for the 8-bit variant

Applies when `(size == '00' && opc == '01')`

<div>

    LDR  <Bt>, [<Xn|SP>, #<simm>]!

</div>

###### Encoding for the 16-bit variant

Applies when `(size == '01' && opc == '01')`

<div>

    LDR  <Ht>, [<Xn|SP>, #<simm>]!

</div>

###### Encoding for the 32-bit variant

Applies when `(size == '10' && opc == '01')`

<div>

    LDR  <St>, [<Xn|SP>, #<simm>]!

</div>

###### Encoding for the 64-bit variant

Applies when `(size == '11' && opc == '01')`

<div>

    LDR  <Dt>, [<Xn|SP>, #<simm>]!

</div>

###### Encoding for the 128-bit variant

Applies when `(size == '00' && opc == '11')`

<div>

    LDR  <Qt>, [<Xn|SP>, #<simm>]!

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_FP) then EndOfDecode(Decode_UNDEF); end;
    if opc[1] == ‘1’ && size != ‘00’ then EndOfDecode(Decode_UNDEF); end;
    let scale : integer{} = if opc[1] == ‘1’ then 4 else UInt(size);
    let wback : boolean = TRUE;
    let postindex : boolean = FALSE;
    let offset : bits(64) = SignExtend{64}(imm9);

</div>

###### Unsigned offset

###### (FEAT_FP)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89cb4?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89cb4" />

</div>

###### Encoding for the 8-bit variant

Applies when `(size == '00' && opc == '01')`

<div>

    LDR  <Bt>, [<Xn|SP>{, #<pimm>}]

</div>

###### Encoding for the 16-bit variant

Applies when `(size == '01' && opc == '01')`

<div>

    LDR  <Ht>, [<Xn|SP>{, #<pimm>}]

</div>

###### Encoding for the 32-bit variant

Applies when `(size == '10' && opc == '01')`

<div>

    LDR  <St>, [<Xn|SP>{, #<pimm>}]

</div>

###### Encoding for the 64-bit variant

Applies when `(size == '11' && opc == '01')`

<div>

    LDR  <Dt>, [<Xn|SP>{, #<pimm>}]

</div>

###### Encoding for the 128-bit variant

Applies when `(size == '00' && opc == '11')`

<div>

    LDR  <Qt>, [<Xn|SP>{, #<pimm>}]

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_FP) then EndOfDecode(Decode_UNDEF); end;
    if opc[1] == ‘1’ && size != ‘00’ then EndOfDecode(Decode_UNDEF); end;
    let scale : integer{} = if opc[1] == ‘1’ then 4 else UInt(size);
    let wback : boolean = FALSE;
    let postindex : boolean = FALSE;
    let offset : bits(64) = LSL(ZeroExtend{64}(imm12), scale);

</div>

###### Assembler Symbols

\<Bt\>  
<a href="" id="isa_ldr_imm_fpsimd_bt">​</a>

Is the 8-bit name of the SIMD&FP register to be transferred, encoded in the “Rt” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_ldr_imm_fpsimd_xnsp_option">​</a>

Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the “Rn” field.

<!-- -->

\<simm\>  
<a href="" id="isa_ldr_imm_fpsimd_simm__3">​</a>

Is the signed immediate byte offset, in the range -256 to 255, encoded in the “imm9” field.

<!-- -->

\<Ht\>  
<a href="" id="isa_ldr_imm_fpsimd_ht">​</a>

Is the 16-bit name of the SIMD&FP register to be transferred, encoded in the “Rt” field.

<!-- -->

\<St\>  
<a href="" id="isa_ldr_imm_fpsimd_st">​</a>

Is the 32-bit name of the SIMD&FP register to be transferred, encoded in the “Rt” field.

<!-- -->

\<Dt\>  
<a href="" id="isa_ldr_imm_fpsimd_dt">​</a>

Is the 64-bit name of the SIMD&FP register to be transferred, encoded in the “Rt” field.

<!-- -->

\<Qt\>  
<a href="" id="isa_ldr_imm_fpsimd_qt">​</a>

Is the 128-bit name of the SIMD&FP register to be transferred, encoded in the “Rt” field.

<!-- -->

\<pimm\>  
<a href="" id="isa_ldr_imm_fpsimd_pimm">​</a>

For the “8-bit” variant: is the optional positive immediate byte offset, in the range 0 to 4095, defaulting to 0 and encoded in the “imm12” field.

<a href="" id="isa_ldr_imm_fpsimd_pimm__4">​</a>

For the “16-bit” variant: is the optional positive immediate byte offset, a multiple of 2 in the range 0 to 8190, defaulting to 0 and encoded in the “imm12” field as \<pimm\>/2.

<a href="" id="isa_ldr_imm_fpsimd_pimm__6">​</a>

For the “32-bit” variant: is the optional positive immediate byte offset, a multiple of 4 in the range 0 to 16380, defaulting to 0 and encoded in the “imm12” field as \<pimm\>/4.

<a href="" id="isa_ldr_imm_fpsimd_pimm__8">​</a>

For the “64-bit” variant: is the optional positive immediate byte offset, a multiple of 8 in the range 0 to 32760, defaulting to 0 and encoded in the “imm12” field as \<pimm\>/8.

<a href="" id="isa_ldr_imm_fpsimd_pimm__3">​</a>

For the “128-bit” variant: is the optional positive immediate byte offset, a multiple of 16 in the range 0 to 65520, defaulting to 0 and encoded in the “imm12” field as \<pimm\>/16.

###### Shared Decode

<div>

    let t : integer{} = UInt(Rt);
    let n : integer{} = UInt(Rn);
    let datasize : integer{} = 8 << scale;
    let nontemporal : boolean = FALSE;
    let tagchecked : boolean = wback || n != 31;

</div>

###### Operation

<div>

    AArch64_CheckFPEnabled();
    var address : bits(64);
    let privileged : boolean = PSTATE.EL != EL0;
    let accdesc : AccessDescriptor = CreateAccDescASIMD(MemOp_LOAD, nontemporal, tagchecked,
                                                        privileged);
    if n == 31 then
        CheckSPAlignment();
        address = SP{64}();
    else
        address = X{64}(n);
    end;
    if !postindex then
        address = AddressAdd(address, offset, accdesc);
    end;
    V{datasize}(t) = Mem{datasize}(address, accdesc);
    if wback then
        if postindex then
            address = AddressAdd(address, offset, accdesc);
        end;
        if n == 31 then
            SP{64}() = address;
        else
            X{64}(n) = address;
        end;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
