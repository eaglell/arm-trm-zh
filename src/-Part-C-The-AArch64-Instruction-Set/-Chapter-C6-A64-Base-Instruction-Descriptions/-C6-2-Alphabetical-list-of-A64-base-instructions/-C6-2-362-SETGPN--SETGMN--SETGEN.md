##### ​C6.2.362 SETGPN, SETGMN, SETGEN

##### C6.2.362 SETGPN, SETGMN, SETGEN

Memory set with tag setting, non-temporal

These instructions set a requested number of bytes in memory to the value in the least significant byte of the source data register and store an Allocation Tag to memory for each Tag Granule written. The Allocation Tag is calculated from the Logical Address Tag in the register that holds the first address to be set. The prologue, main, and epilogue instructions are expected to be run in succession and to appear consecutively in memory: SETGPN, then SETGMN, and then SETGEN.

SETGPN performs some preconditioning of the arguments suitable for using the SETGMN instruction, and sets an <span class="small">IMPLEMENTATION DEFINED</span> portion of the requested number of bytes. SETGMN sets a further <span class="small">IMPLEMENTATION DEFINED</span> portion of the remaining bytes. SETGEN sets any final remaining bytes.

> #### Note
>
> The ability to set an <span class="small">IMPLEMENTATION DEFINED</span> number of bytes allows an implementation to optimize how the bytes being set are divided between the different instructions.

For more information on exceptions specific to memory set instructions, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-5-Synchronous-exception-types?lang=en#mdsec_memcpy_and_memset_exceptions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-5-Synchronous-exception-types?lang=en#mdsec_memcpy_and_memset_exceptions">Memory Copy and Memory Set exceptions</a>.

The architecture supports two algorithms for the memory set: option A and option B. Which algorithm is used is <span class="small">IMPLEMENTATION DEFINED</span>.

> #### Note
>
> Portable software should not assume that the choice of algorithm is constant.

For SETGPN:

- If Xn\[63\] == `'1'`, the set size is saturated to `0x7FFFFFFFFFFFFFF0`.

On completion of SETGPN, option A:

- Xn holds -1 times the number of bytes in the saturated set size remaining to be set.
- Xd holds the original Xd + saturated set size.
- PSTATE.{N,Z,C,V} are set to {0,0,0,0}.

On completion of SETGPN, option B:

- Xn holds the number of bytes in the saturated set size remaining to be set.
- Xd holds the lowest address that has not been set.
- PSTATE.{N,Z,C,V} are set to {0,0,1,0}.

For SETGMN, option A, when PSTATE.C = `'0'`:

- Xn holds a signed 64-bit integer.
- Xn holds -1 times the number of bytes remaining to be set.
- Xd holds the lowest address to be set - Xn.
- On completion of the instruction, Xn holds -1 times the number of bytes remaining to be set.

For SETGMN, option B, when PSTATE.C = `'1'`:

- Xn holds the number of bytes remaining to be set.
- Xd holds the lowest address to be set.
- On completion of the instruction:
  - Xn holds the number of bytes remaining to be set.
  - Xd holds the lowest address that has not been set.

For SETGEN, option A, when PSTATE.C = `'0'`:

- Xn holds a signed 64-bit integer.
- Xn holds -1 times the number of bytes remaining to be set.
- Xd holds the lowest address to be set - Xn.
- On completion of the instruction, Xn holds 0.

For SETGEN, option B, when PSTATE.C = `'1'`:

- Xn holds the number of bytes remaining to be set.
- Xd holds the lowest address to be set.
- On completion of the instruction:
  - Xn holds 0.
  - Xd holds the lowest address that has not been set.

###### Integer

###### (FEAT_MOPS && FEAT_MTE)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b07c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b07c" />

</div>

###### Encoding for the Prologue variant

Applies when `(op2 == '0010')`

<div>

    SETGPN  [<Xd>]!, <Xn>!, <Xs>

</div>

###### Encoding for the Main variant

Applies when `(op2 == '0110')`

<div>

    SETGMN  [<Xd>]!, <Xn>!, <Xs>

</div>

###### Encoding for the Epilogue variant

Applies when `(op2 == '1010')`

<div>

    SETGEN  [<Xd>]!, <Xn>!, <Xs>

</div>

###### Decode for all variants of this encoding

<div>

    if (!IsFeatureImplemented(FEAT_MOPS) ||
          !IsFeatureImplemented(FEAT_MTE) || sz != ‘00’) then
        EndOfDecode(Decode_UNDEF);
    end;
    var memset : SETParams;
    memset.d = UInt(Rd);
    memset.s = UInt(Rs);
    memset.n = UInt(Rn);
    let options : bits(2) = op2[1:0];
    let nontemporal : boolean = options[1] == ‘1’;
    case op2[3:2] of
        when ‘00’ => memset.stage = MOPSStage_Prologue;
        when ‘01’ => memset.stage = MOPSStage_Main;
        when ‘10’ => memset.stage = MOPSStage_Epilogue;
        otherwise => EndOfDecode(Decode_UNDEF);
    end;

</div>

For information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>, and particularly <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-17-CONSTRAINED-UNPREDICTABLE-behavior-for-A64-instructions?lang=en#cegdgddag2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-17-CONSTRAINED-UNPREDICTABLE-behavior-for-A64-instructions?lang=en#cegdgddag2">Memory Copy and Memory Set SET*</a> and <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-13-Crossing-a-page-boundary-with-different-memory-types-or-Shareability-attributes?lang=en#cegccgae" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-13-Crossing-a-page-boundary-with-different-memory-types-or-Shareability-attributes?lang=en#cegccgae">Crossing a page boundary with different memory types or Shareability attributes</a>.

###### Assembler Symbols

\<Xd\>  
<a href="" id="isa_setgpn_xdorxzr__4">​</a>

For the “Prologue” variant: is the 64-bit name of the general-purpose register that holds an encoding of the destination address (an integer multiple of 16) and is updated by the instruction, encoded in the “Rd” field.

<a href="" id="isa_setgpn_xdorxzr__5">​</a>

For the “Epilogue” and “Main” variants: is the 64-bit name of the general-purpose register that holds an encoding of the destination address (an integer multiple of 16) and for option B is updated by the instruction, encoded in the “Rd” field.

<!-- -->

\<Xn\>  
<a href="" id="isa_setgpn_xnorxzr__8">​</a>

For the “Prologue” variant: is the 64-bit name of the general-purpose register that holds the number of bytes to be set (an integer multiple of 16) and is updated by the instruction, encoded in the “Rn” field.

<a href="" id="isa_setgpn_xnorxzr__9">​</a>

For the “Main” variant: is the 64-bit name of the general-purpose register that holds an encoding of the number of bytes to be set (an integer multiple of 16) and is updated by the instruction, encoded in the “Rn” field.

<a href="" id="isa_setgpn_xnorxzr__10">​</a>

For the “Epilogue” variant: is the 64-bit name of the general-purpose register that holds an encoding of the number of bytes to be set (an integer multiple of 16) and is set to zero on completion of the instruction, encoded in the “Rn” field.

<!-- -->

\<Xs\>  
<a href="" id="isa_setgpn_xsorxzr__8">​</a>

For the “Main” and “Prologue” variants: is the 64-bit name of the general-purpose register that holds the source data in bits\<7:0\>, encoded in the “Rs” field.

<a href="" id="isa_setgpn_xsorxzr__7">​</a>

For the “Epilogue” variant: is the 64-bit name of the general-purpose register that holds the source data, encoded in the “Rs” field.

###### Operation

<div>

    CheckMOPSEnabled();
    memset.is_setg  = TRUE;
    CheckSETConstrainedUnpredictable(memset);
    let data : bits(8) = X{8}(memset.s);
    var B : MOPSBlockSize = 0;
    memset.nzcv = PSTATE.[N,Z,C,V];
    memset.toaddress = X{64}(memset.d);
    if memset.stage == MOPSStage_Prologue then
        memset.setsize = UInt(X{64}(memset.n));
    else
        memset.setsize = SInt(X{64}(memset.n));
    end;
    memset.implements_option_a = SETGOptionA();
    let privileged : boolean = (if options[0] == ‘1’ then AArch64_IsUnprivAccessPriv()
                                                     else PSTATE.EL != EL0);
    let accdesc : AccessDescriptor = CreateAccDescSTGMOPS(privileged, nontemporal);
    if memset.stage == MOPSStage_Prologue then
        if memset.setsize > ArchMaxMOPSSETGSize then
            memset.setsize = ArchMaxMOPSSETGSize;
        end;
        if ((memset.setsize != 0 && !IsAlignedSize(memset.toaddress, TAG_GRANULE)) ||
                !IsAlignedSize(memset.setsize[63:0], TAG_GRANULE)) then
            let fault : FaultRecord = AlignmentFault(accdesc, memset.toaddress);
            AArch64_Abort(fault);
        end;
        if memset.implements_option_a then
            memset.nzcv = ‘0000’;
            memset.toaddress = memset.toaddress + memset.setsize;
            memset.setsize   = 0 - memset.setsize;
        else
            memset.nzcv = ‘0010’;
        end;
    end;
    memset.stagesetsize = MemSetStageSize(memset);
    if memset.stage != MOPSStage_Prologue then
        CheckMemSetParams(memset, options);
        var fault_address : bits(64);
        if memset.implements_option_a then
            fault_address = memset.toaddress + memset.setsize;
        else
            fault_address = memset.toaddress;
        end;
        if (memset.setsize != 0 && (memset.stagesetsize != 0 || MemStageSetZeroSizeCheck()) &&
              !IsAlignedSize(memset.toaddress, TAG_GRANULE)) then
            let fault : FaultRecord = AlignmentFault(accdesc, fault_address);
            AArch64_Abort(fault);
        end;
        if ((memset.stagesetsize != 0 || MemStageSetZeroSizeCheck()) &&
               !IsAlignedSize(memset.setsize[63:0], TAG_GRANULE)) then
            let fault : FaultRecord = AlignmentFault(accdesc, fault_address);
            AArch64_Abort(fault);
        end;
    end;
    var tags_set : integer;
    var memaddrdesc : AddressDescriptor;
    var memstatus : PhysMemRetStatus;
    var tagmemaddrdesc : AddressDescriptor;
    var tagmemstatus : PhysMemRetStatus;
    var fault : boolean    = FALSE;
    var tagfault : boolean = FALSE;
    if memset.implements_option_a then
        while memset.stagesetsize < 0 && !fault && !tagfault looplimit ArchMaxMOPSSETGSize do
            // IMP DEF selection of the block size that is worked on. While many
            // implementations might make this constant, that is not assumed.
            B = SETSizeChoice(memset, TAG_GRANULE);
            assert B <= -1 * memset.stagesetsize && B[3:0] == ‘0000’;
            (-, memaddrdesc, memstatus) = MemSetBytes(memset.toaddress + memset.setsize,
                                                      data, B, accdesc);
            let tag : bits(4) = AArch64_AllocationTagFromAddress(memset.toaddress + memset.setsize);
            (tags_set, tagmemaddrdesc, tagmemstatus) = MemSetTags(memset.toaddress + memset.setsize,
                                                                  tag, B, accdesc);
            fault    = IsFault(memaddrdesc)    || IsFault(memstatus);
            tagfault = IsFault(tagmemaddrdesc) || IsFault(tagmemstatus);
            if !fault && !tagfault then
                memset.setsize      = memset.setsize      + B;
                memset.stagesetsize = memset.stagesetsize + B;
            end;
        end;
    else
        while memset.stagesetsize > 0 && !fault && !tagfault looplimit ArchMaxMOPSSETGSize do
            // IMP DEF selection of the block size that is worked on. While many
            // implementations might make this constant, that is not assumed.
            B = SETSizeChoice(memset, TAG_GRANULE);
            assert B <= memset.stagesetsize && B[3:0] == ‘0000’;
            (-, memaddrdesc, memstatus) = MemSetBytes(memset.toaddress, data, B, accdesc);
            let tag : bits(4) = AArch64_AllocationTagFromAddress(memset.toaddress);
            (tags_set, tagmemaddrdesc, tagmemstatus) = MemSetTags(memset.toaddress, tag,
                                                                  B, accdesc);
            fault    = IsFault(memaddrdesc)    || IsFault(memstatus);
            tagfault = IsFault(tagmemaddrdesc) || IsFault(tagmemstatus);
            if !fault && !tagfault then
                memset.toaddress    = memset.toaddress    + B;
                memset.setsize      = memset.setsize      - B;
                memset.stagesetsize = memset.stagesetsize - B;
            end;
        end;
    end;
    UpdateSetRegisters(memset, fault || tagfault, tags_set * TAG_GRANULE);
    if fault then
        if IsFault(memaddrdesc) then
            AArch64_Abort(memaddrdesc.fault);
        else
            let iswrite : boolean = TRUE;
            HandleExternalAbort(memstatus, iswrite, memaddrdesc, B, accdesc);
        end;
    elsif tagfault then
        if IsFault(tagmemaddrdesc) then
            AArch64_Abort(tagmemaddrdesc.fault);
        else
            let iswrite : boolean = TRUE;
            HandleExternalAbort(tagmemstatus, iswrite, tagmemaddrdesc, 1, accdesc);
        end;
    end;
    if memset.stage == MOPSStage_Prologue then
        PSTATE.[N,Z,C,V] = memset.nzcv;
    end;

</div>
