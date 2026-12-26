##### ​C7.2.235
LDR (literal, SIMD&FP)

##### C7.2.235 LDR (literal, SIMD&FP)

Load SIMD&FP register (PC-relative literal)

This instruction loads a SIMD&FP register from memory. The address that is used for the load is calculated from the PC value and an immediate offset.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

This instruction is legal in Streaming SVE mode.

###### Literal

###### (FEAT_FP)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a7e3?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a7e3" />

</div>

###### Encoding for the 32-bit variant

Applies when `(opc == '00')`

<div>

    LDR  <St>, <label>

</div>

###### Encoding for the 64-bit variant

Applies when `(opc == '01')`

<div>

    LDR  <Dt>, <label>

</div>

###### Encoding for the 128-bit variant

Applies when `(opc == '10')`

<div>

    LDR  <Qt>, <label>

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_FP) then EndOfDecode(Decode_UNDEF); end;
    let t : integer{} = UInt(Rt);
    if opc == ‘11’ then EndOfDecode(Decode_UNDEF); end;
    let size : integer{} = 4 << (UInt(opc) as integer{0..2});
    let nontemporal : boolean = FALSE;
    let tagchecked : boolean = FALSE;
    let offset : bits(64) = SignExtend{64}(imm19::‘00’);

</div>

###### Assembler Symbols

\<St\>  
<a href="" id="isa_ldr_lit_fpsimd_fpfar_st">​</a>

Is the 32-bit name of the SIMD&FP register to be loaded, encoded in the “Rt” field.

<!-- -->

\<label\>  
<a href="" id="isa_ldr_lit_fpsimd_imm19_offset__2">​</a>

Is the program label from which the data is to be loaded. Its offset from the address of this instruction, in the range +/-1MB, is encoded as “imm19” times 4.

<!-- -->

\<Dt\>  
<a href="" id="isa_ldr_lit_fpsimd_fpfar_dt">​</a>

Is the 64-bit name of the SIMD&FP register to be loaded, encoded in the “Rt” field.

<!-- -->

\<Qt\>  
<a href="" id="isa_ldr_lit_fpsimd_qt__2">​</a>

Is the 128-bit name of the SIMD&FP register to be loaded, encoded in the “Rt” field.

###### Operation

<div>

    let address : bits(64) = PC64() + offset;
    AArch64_CheckFPEnabled();
    let privileged : boolean = PSTATE.EL != EL0;
    let accdesc : AccessDescriptor = CreateAccDescASIMD(MemOp_LOAD, nontemporal,
                                                           tagchecked, privileged);
    let data : bits(size*8) = Mem{size*8}(address, accdesc);
    V{size*8}(t) = data;

</div>
