##### ​C7.2.232
LDNP (SIMD&FP)

##### C7.2.232 LDNP (SIMD&FP)

Load pair of SIMD&FP registers, with non-temporal hint

This instruction loads a pair of SIMD&FP registers from memory, issuing a hint to the memory system that the access is non-temporal. The address that is used for the load is calculated from a base register value and an optional immediate offset.

For information about non-temporal pair instructions, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-2-Loads-and-stores/-C3-2-14-Load-store-scalar-SIMD-and-floating-point?lang=en#babjadhh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-2-Loads-and-stores/-C3-2-14-Load-store-scalar-SIMD-and-floating-point?lang=en#babjadhh">Load/Store SIMD and Floating-point non-temporal pair</a>.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

This instruction is legal in Streaming SVE mode.

###### Signed offset

###### (FEAT_FP)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b1a2?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b1a2" />

</div>

###### Encoding for the 32-bit variant

Applies when `(opc == '00')`

<div>

    LDNP  <St1>, <St2>, [<Xn|SP>{, #<imm>}]

</div>

###### Encoding for the 64-bit variant

Applies when `(opc == '01')`

<div>

    LDNP  <Dt1>, <Dt2>, [<Xn|SP>{, #<imm>}]

</div>

###### Encoding for the 128-bit variant

Applies when `(opc == '10')`

<div>

    LDNP  <Qt1>, <Qt2>, [<Xn|SP>{, #<imm>}]

</div>

###### Decode for all variants of this encoding

    // Empty.

For information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>, and particularly <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-17-CONSTRAINED-UNPREDICTABLE-behavior-for-A64-instructions?lang=en#chdhfefi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-17-CONSTRAINED-UNPREDICTABLE-behavior-for-A64-instructions?lang=en#chdhfefi">LDNP (SIMD&amp;FP)</a>.

###### Assembler Symbols

\<St1\>  
<a href="" id="isa_ldnp_fpsimd_st1">​</a>

Is the 32-bit name of the first SIMD&FP register to be transferred, encoded in the “Rt” field.

<!-- -->

\<St2\>  
<a href="" id="isa_ldnp_fpsimd_st2">​</a>

Is the 32-bit name of the second SIMD&FP register to be transferred, encoded in the “Rt2” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_ldnp_fpsimd_xnsp_option">​</a>

Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the “Rn” field.

<!-- -->

\<imm\>  
<a href="" id="isa_ldnp_fpsimd_imm__4">​</a>

For the “32-bit” variant: is the optional signed immediate byte offset, a multiple of 4 in the range -256 to 252, defaulting to 0 and encoded in the “imm7” field as \<imm\>/4.

<a href="" id="isa_ldnp_fpsimd_imm__5">​</a>

For the “64-bit” variant: is the optional signed immediate byte offset, a multiple of 8 in the range -512 to 504, defaulting to 0 and encoded in the “imm7” field as \<imm\>/8.

<a href="" id="isa_ldnp_fpsimd_imm__6">​</a>

For the “128-bit” variant: is the optional signed immediate byte offset, a multiple of 16 in the range -1024 to 1008, defaulting to 0 and encoded in the “imm7” field as \<imm\>/16.

<!-- -->

\<Dt1\>  
<a href="" id="isa_ldnp_fpsimd_dt1">​</a>

Is the 64-bit name of the first SIMD&FP register to be transferred, encoded in the “Rt” field.

<!-- -->

\<Dt2\>  
<a href="" id="isa_ldnp_fpsimd_dt2">​</a>

Is the 64-bit name of the second SIMD&FP register to be transferred, encoded in the “Rt2” field.

<!-- -->

\<Qt1\>  
<a href="" id="isa_ldnp_fpsimd_qt1">​</a>

Is the 128-bit name of the first SIMD&FP register to be transferred, encoded in the “Rt” field.

<!-- -->

\<Qt2\>  
<a href="" id="isa_ldnp_fpsimd_qt2">​</a>

Is the 128-bit name of the second SIMD&FP register to be transferred, encoded in the “Rt2” field.

###### Shared Decode

<div>

    if !IsFeatureImplemented(FEAT_FP) then EndOfDecode(Decode_UNDEF); end;
    let t : integer{} = UInt(Rt);
    let t2 : integer{} = UInt(Rt2);
    let n : integer{} = UInt(Rn);
    let nontemporal : boolean = TRUE;
    let scale : integer{} = 2 + (UInt(opc) as integer{0..2});
    let datasize : integer{} = 8 << scale;
    let offset : bits(64) = LSL(SignExtend{64}(imm7), scale);
    let tagchecked : boolean = n != 31;
    var rt_unknown : boolean = FALSE;
    if t == t2 then
        let c : Constraint = ConstrainUnpredictable(Unpredictable_LDPOVERLAP);
        assert c IN {Constraint_UNKNOWN, Constraint_UNDEF, Constraint_NOP};
        case c of
            when Constraint_UNKNOWN =>    rt_unknown = TRUE;    // Result is UNKNOWN
            when Constraint_UNDEF =>      EndOfDecode(Decode_UNDEF);
            when Constraint_NOP =>        EndOfDecode(Decode_NOP);
        end;
    end;

</div>

###### Operation

<div>

    AArch64_CheckFPEnabled();
    var address : bits(64);
    let privileged : boolean = PSTATE.EL != EL0;
    let ispair : boolean = TRUE;
    let accdesc : AccessDescriptor = CreateAccDescASIMD(MemOp_LOAD, nontemporal, tagchecked,
                                                        privileged, ispair);
    if n == 31 then
        CheckSPAlignment();
        address = SP{64}();
    else
        address = X{64}(n);
    end;
    address = AddressAdd(address, offset, accdesc);
    let data : bits(2*datasize) = Mem{2*datasize}(address, accdesc);
    if rt_unknown then
        V{datasize}(t) = ARBITRARY : bits(datasize);
    elsif BigEndian(accdesc.acctype) then
        V{datasize}(t2) = data[(datasize-1):0];
        V{datasize}(t)  = data[(2*datasize-1):datasize];
    else
        V{datasize}(t)  = data[(datasize-1):0];
        V{datasize}(t2) = data[(2*datasize-1):datasize];
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
