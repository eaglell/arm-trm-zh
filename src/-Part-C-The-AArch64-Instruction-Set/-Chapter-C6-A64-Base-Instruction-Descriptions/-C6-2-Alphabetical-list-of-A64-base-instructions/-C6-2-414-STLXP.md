##### ​C6.2.414 STLXP

##### C6.2.414 STLXP

Store-release exclusive pair of registers

This instruction stores two 32-bit words or two 64-bit doublewords to a memory location if the PE has exclusive access to the memory address, from two registers, and returns a status value of 0 if the store was successful, or of 1 if no store was performed. See <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores?lang=en#chdcgdja" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores?lang=en#chdcgdja">Synchronization and semaphores</a>. For information on single-copy atomicity and alignment requirements, see <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-2-Atomicity-in-the-Arm-architecture/-B2-2-1-Requirements-for-single-copy-atomicity?lang=en#chddcbcc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-2-Atomicity-in-the-Arm-architecture/-B2-2-1-Requirements-for-single-copy-atomicity?lang=en#chddcbcc">Requirements for single-copy atomicity</a> and <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-8-Alignment-support/-B2-8-2-Alignment-of-data-accesses?lang=en#chdffegj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-8-Alignment-support/-B2-8-2-Alignment-of-data-accesses?lang=en#chdffegj">Alignment of data accesses</a>. If a 64-bit pair Store-Exclusive succeeds, it causes a single-copy atomic update of the 128-bit memory location being updated. The instruction also has memory ordering semantics, as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-10-Load-Acquire--Load-AcquirePC--and-Store-Release?lang=en#beihchef" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-10-Load-Acquire--Load-AcquirePC--and-Store-Release?lang=en#beihchef">Load-Acquire, Store-Release</a>. For information about addressing modes, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb">Load/Store addressing modes</a>.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a14d?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a14d" />

</div>

###### Encoding for the 32-bit variant

Applies when `(sz == '0')`

<div>

    STLXP  <Ws>, <Wt1>, <Wt2>, [<Xn|SP>{, #0}]

</div>

###### Encoding for the 64-bit variant

Applies when `(sz == '1')`

<div>

    STLXP  <Ws>, <Xt1>, <Xt2>, [<Xn|SP>{, #0}]

</div>

###### Decode for all variants of this encoding

<div>

    let s : integer{} = UInt(Rs);
    let t : integer{} = UInt(Rt);
    let t2 : integer{} = UInt(Rt2);
    let n : integer{} = UInt(Rn);
    let elsize : integer{} = 32 << UInt(sz);
    let datasize : integer{} = elsize * 2;
    let acqrel : boolean = TRUE;
    let tagchecked : boolean = n != 31;
    var rt_unknown : boolean = FALSE;
    var rn_unknown : boolean = FALSE;
    if s == t || s == t2 then
        let c : Constraint = ConstrainUnpredictable(Unpredictable_DATAOVERLAP);
        assert c IN {Constraint_UNKNOWN, Constraint_UNDEF, Constraint_NOP};
        case c of
            when Constraint_UNKNOWN =>    rt_unknown = TRUE;    // store UNKNOWN value
            when Constraint_UNDEF =>      EndOfDecode(Decode_UNDEF);
            when Constraint_NOP =>        EndOfDecode(Decode_NOP);
        end;
    end;
    if s == n && n != 31 then
        let c : Constraint = ConstrainUnpredictable(Unpredictable_BASEOVERLAP);
        assert c IN {Constraint_UNKNOWN, Constraint_UNDEF, Constraint_NOP};
        case c of
            when Constraint_UNKNOWN =>    rn_unknown = TRUE;    // address is UNKNOWN
            when Constraint_UNDEF =>      EndOfDecode(Decode_UNDEF);
            when Constraint_NOP =>        EndOfDecode(Decode_NOP);
        end;
    end;

</div>

For information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>, and particularly <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-16-CONSTRAINED-UNPREDICTABLE-behaviors-with-Load-Exclusive-Store-Exclusive-pairs?lang=en#cjadeahi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-16-CONSTRAINED-UNPREDICTABLE-behaviors-with-Load-Exclusive-Store-Exclusive-pairs?lang=en#cjadeahi"><span class="small">CONSTRAINED UNPREDICTABLE</span> behaviors with Load-Exclusive/Store-Exclusive pairs</a> and <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-17-CONSTRAINED-UNPREDICTABLE-behavior-for-A64-instructions?lang=en#chdhfhjg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-17-CONSTRAINED-UNPREDICTABLE-behavior-for-A64-instructions?lang=en#chdhfhjg">STLXP</a>.

###### Assembler Symbols

\<Ws\>  
<a href="" id="isa_stlxp_wsorwzr__4">​</a>

Is the 32-bit name of the general-purpose register into which the status result of the store exclusive is written, encoded in the “Rs” field. The value returned is:

0  
If the operation updates memory.

1  
If the operation fails to update memory.

<!-- -->

\<Wt1\>  
<a href="" id="isa_stlxp_wt1orwzr">​</a>

Is the 32-bit name of the first general-purpose register to be transferred, encoded in the “Rt” field.

<!-- -->

\<Wt2\>  
<a href="" id="isa_stlxp_wt2orwzr">​</a>

Is the 32-bit name of the second general-purpose register to be transferred, encoded in the “Rt2” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_stlxp_xnsp_option">​</a>

Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the “Rn” field.

<!-- -->

\<Xt1\>  
<a href="" id="isa_stlxp_xt1orxzr">​</a>

Is the 64-bit name of the first general-purpose register to be transferred, encoded in the “Rt” field.

<!-- -->

\<Xt2\>  
<a href="" id="isa_stlxp_xt2orxzr">​</a>

Is the 64-bit name of the second general-purpose register to be transferred, encoded in the “Rt2” field.

Aborts and alignment

If a synchronous Data Abort or Watchpoint exception is generated by the execution of this instruction:

- Memory is not updated.
- `<Ws>` is not updated.

Accessing an address that is not aligned to the size of the data being accessed causes an Alignment fault Data Abort exception to be generated, subject to the following rules:

- If `AArch64_ExclusiveMonitorsPass()` returns TRUE, the exception is generated.
- Otherwise, it is <span class="small">IMPLEMENTATION DEFINED</span> whether the exception is generated.

If `AArch64_ExclusiveMonitorsPass()` returns FALSE and the memory address, if accessed, would generate a synchronous Data Abort or Watchpoint exception, it is <span class="small">IMPLEMENTATION DEFINED</span> whether the exception is generated.

###### Operation

<div>

    var address : bits(64);
    var data : bits(datasize);
    let dbytes : integer{} = datasize DIV 8;
    let privileged : boolean = PSTATE.EL != EL0;
    let ispair : boolean = FALSE;
    let accdesc : AccessDescriptor = CreateAccDescExLDST(MemOp_STORE, acqrel, tagchecked,
                                                         privileged, ispair, t, t2);
    if n == 31 then
        CheckSPAlignment();
        address = SP{64}();
    elsif rn_unknown then
        address = ARBITRARY : bits(64);
    else
        address = X{64}(n);
    end;
    if rt_unknown then
        data = ARBITRARY : bits(datasize);
    else
        let el1 : bits(datasize DIV 2) = X{datasize DIV 2}(t);
        let el2 : bits(datasize DIV 2) = X{datasize DIV 2}(t2);
        data = if BigEndian(accdesc.acctype) then el1::el2 else el2::el1;
    end;
    var status : bit = ‘1’;
    // Check whether the Exclusives monitors are set to include the
    // physical memory locations corresponding to virtual address
    // range [address, address+dbytes-1].
    // If AArch64_ExclusiveMonitorsPass() returns FALSE and the memory address,
    // if accessed, would generate a synchronous Data Abort or Watchpoint exception,
    // it is IMPLEMENTATION DEFINED whether the exception is generated.
    // If FEAT_SPE is implemented, it is also IMPLEMENTATION DEFINED whether or not the
    // physical address packet is output when permitted and when
    // AArch64_ExclusiveMonitorsPass() returns FALSE for a Store Exclusive instruction.
    // This behavior is not reflected here due to the previously stated limitation.
    if AArch64_ExclusiveMonitorsPass(address, dbytes, accdesc) then
        // This atomic write will be rejected if it does not refer
        // to the same physical locations after address translation.
        Mem{datasize}(address, accdesc) = data;
        status = ExclusiveMonitorsStatus();
    end;
    X{32}(s) = ZeroExtend{32}(status);

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
