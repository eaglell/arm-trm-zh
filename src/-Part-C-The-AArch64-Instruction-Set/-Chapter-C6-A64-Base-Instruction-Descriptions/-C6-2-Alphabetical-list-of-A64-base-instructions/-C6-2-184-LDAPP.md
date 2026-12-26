##### ​C6.2.184
LDAPP

##### C6.2.184 LDAPP

Load-acquire RCpc pair of registers

This instruction calculates an address from a base register value, loads two 64-bit doublewords from memory, and writes them to two registers. Explicit Memory effects produced by this instruction have AcquirePC semantics. For information about memory ordering semantics, see <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-10-Load-Acquire--Load-AcquirePC--and-Store-Release?lang=en#beihchef" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-10-Load-Acquire--Load-AcquirePC--and-Store-Release?lang=en#beihchef">Load-Acquire, Load-AcquirePC, and Store-Release</a>.

For information about addressing modes, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb">Load/Store addressing modes</a>.

###### No offset

###### (FEAT_LSCP)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89fd7?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89fd7" />

</div>

###### Encoding

<div>

    LDAPP  <Xt1>, <Xt2>, [<Xn|SP>{, #0}]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_LSCP) then EndOfDecode(Decode_UNDEF); end;
    let t : integer{} = UInt(Rt);
    let t2 : integer{} = UInt(Rt2);
    let n : integer{} = UInt(Rn);
    let acquire : boolean = TRUE;
    let tagchecked : boolean = n != 31;
    let lscp : boolean = TRUE;
    let ispair : boolean = TRUE;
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

For information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>, and particularly <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-17-CONSTRAINED-UNPREDICTABLE-behavior-for-A64-instructions?lang=en#chdbbbdg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-17-CONSTRAINED-UNPREDICTABLE-behavior-for-A64-instructions?lang=en#chdbbbdg">LDP and LDIAPP</a>, which applies when t==t2.

###### Assembler Symbols

\<Xt1\>  
<a href="" id="isa_ldapp_gen_xt1orxzr">​</a>

Is the 64-bit name of the first general-purpose register to be transferred, encoded in the “Rt” field.

<!-- -->

\<Xt2\>  
<a href="" id="isa_ldapp_gen_xt2orxzr">​</a>

Is the 64-bit name of the second general-purpose register to be transferred, encoded in the “Rt2” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_ldapp_gen_xnsp_option">​</a>

Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the “Rn” field.

###### Operation

<div>

    var address : bits(64);
    var data1 : bits(64);
    var data2 : bits(64);
    let accdesc : AccessDescriptor = CreateAccDescLDAcqPC(tagchecked, ispair, acquire, lscp, t, t2);
    if n == 31 then
        CheckSPAlignment();
        address = SP{64}();
    else
        address = X{64}(n);
    end;
    let full_data : bits(128) = Mem{128}(address, accdesc);
    if BigEndian(accdesc.acctype) then
        data2 = full_data[63:0];
        data1 = full_data[127:64];
    else
        data1 = full_data[63:0];
        data2 = full_data[127:64];
    end;
    if rt_unknown then
        data1 = ARBITRARY : bits(64);
        data2 = ARBITRARY : bits(64);
    end;
    X{64}(t) = data1;
    X{64}(t2) = data2;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
