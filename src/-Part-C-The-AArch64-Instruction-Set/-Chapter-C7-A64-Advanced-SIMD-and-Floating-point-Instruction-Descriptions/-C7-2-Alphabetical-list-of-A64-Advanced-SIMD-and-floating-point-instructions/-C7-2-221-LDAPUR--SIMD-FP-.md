##### ​C7.2.221
LDAPUR (SIMD&FP)

##### C7.2.221 LDAPUR (SIMD&FP)

Load-acquire RCpc SIMD&FP register (unscaled offset)

This instruction loads a SIMD&FP register from memory. The address that is used for the load is calculated from a base register value and an optional immediate offset.

The instruction has memory ordering semantics as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-10-Load-Acquire--Load-AcquirePC--and-Store-Release?lang=en#beihchef" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-10-Load-Acquire--Load-AcquirePC--and-Store-Release?lang=en#beihchef">Load-Acquire, Load-AcquirePC, and Store-Release</a>.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

###### Unscaled offset

###### (FEAT_FP && FEAT_LRCPC3)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89972?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89972" />

</div>

###### Encoding for the 8-bit variant

Applies when `(size == '00' && opc == '01')`

<div>

    LDAPUR  <Bt>, [<Xn|SP>{, #<simm>}]

</div>

###### Encoding for the 16-bit variant

Applies when `(size == '01' && opc == '01')`

<div>

    LDAPUR  <Ht>, [<Xn|SP>{, #<simm>}]

</div>

###### Encoding for the 32-bit variant

Applies when `(size == '10' && opc == '01')`

<div>

    LDAPUR  <St>, [<Xn|SP>{, #<simm>}]

</div>

###### Encoding for the 64-bit variant

Applies when `(size == '11' && opc == '01')`

<div>

    LDAPUR  <Dt>, [<Xn|SP>{, #<simm>}]

</div>

###### Encoding for the 128-bit variant

Applies when `(size == '00' && opc == '11')`

<div>

    LDAPUR  <Qt>, [<Xn|SP>{, #<simm>}]

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_FP) || !IsFeatureImplemented(FEAT_LRCPC3) then
        EndOfDecode(Decode_UNDEF);
    end;
    if opc[1] == ‘1’ && size != ‘00’ then EndOfDecode(Decode_UNDEF); end;
    let scale : integer{} = if opc[1] == ‘1’ then 4 else UInt(size);
    let offset : bits(64) = SignExtend{64}(imm9);

</div>

###### Assembler Symbols

\<Bt\>  
<a href="" id="isa_ldapur_fpsimd_bt">​</a>

Is the 8-bit name of the SIMD&FP register to be transferred, encoded in the “Rt” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_ldapur_fpsimd_xnsp_option">​</a>

Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the “Rn” field.

<!-- -->

\<simm\>  
<a href="" id="isa_ldapur_fpsimd_simm">​</a>

Is the optional signed immediate byte offset, in the range -256 to 255, defaulting to 0 and encoded in the “imm9” field.

<!-- -->

\<Ht\>  
<a href="" id="isa_ldapur_fpsimd_ht">​</a>

Is the 16-bit name of the SIMD&FP register to be transferred, encoded in the “Rt” field.

<!-- -->

\<St\>  
<a href="" id="isa_ldapur_fpsimd_st">​</a>

Is the 32-bit name of the SIMD&FP register to be transferred, encoded in the “Rt” field.

<!-- -->

\<Dt\>  
<a href="" id="isa_ldapur_fpsimd_dt">​</a>

Is the 64-bit name of the SIMD&FP register to be transferred, encoded in the “Rt” field.

<!-- -->

\<Qt\>  
<a href="" id="isa_ldapur_fpsimd_qt">​</a>

Is the 128-bit name of the SIMD&FP register to be transferred, encoded in the “Rt” field.

###### Shared Decode

<div>

    let t : integer{} = UInt(Rt);
    let n : integer{} = UInt(Rn);
    let datasize : integer{} = 8 << scale;
    let tagchecked : boolean = n != 31;

</div>

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    var address : bits(64);
    let accdesc : AccessDescriptor = CreateAccDescASIMDAcqRel(MemOp_LOAD, tagchecked);
    if n == 31 then
        CheckSPAlignment();
        address = SP{64}();
    else
        address = X{64}(n);
    end;
    address = AddressAdd(address, offset, accdesc);
    V{datasize}(t) = Mem{datasize}(address, accdesc);

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
