##### ​C6.2.230 LDRSW
(immediate)

##### C6.2.230 LDRSW (immediate)

Load register signed word (immediate)

This instruction loads a word from memory, sign-extends it to 64 bits, and writes the result to a register. The address that is used for the load is calculated from a base register and an immediate offset. For information about addressing modes, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb">Load/Store addressing modes</a>.

It has encodings from 3 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-230-LDRSW--immediate-?lang=en#isa_ldrsw_imm_iclass_post_index" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-230-LDRSW--immediate-?lang=en#isa_ldrsw_imm_iclass_post_index">Post-index</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-230-LDRSW--immediate-?lang=en#isa_ldrsw_imm_iclass_pre_index" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-230-LDRSW--immediate-?lang=en#isa_ldrsw_imm_iclass_pre_index">Pre-index</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-230-LDRSW--immediate-?lang=en#isa_ldrsw_imm_iclass_unsigned_offset" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-230-LDRSW--immediate-?lang=en#isa_ldrsw_imm_iclass_unsigned_offset">Unsigned offset</a>

###### Post-index

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a424?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a424" />

</div>

###### Encoding

<div>

    LDRSW  <Xt>, [<Xn|SP>], #<simm>

</div>

###### Decode for this encoding

<div>

    var wback : boolean = TRUE;
    let postindex : boolean = TRUE;
    let offset : bits(64) = SignExtend{64}(imm9);

</div>

###### Pre-index

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b248?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b248" />

</div>

###### Encoding

<div>

    LDRSW  <Xt>, [<Xn|SP>, #<simm>]!

</div>

###### Decode for this encoding

<div>

    var wback : boolean = TRUE;
    let postindex : boolean = FALSE;
    let offset : bits(64) = SignExtend{64}(imm9);

</div>

###### Unsigned offset

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8abe4?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8abe4" />

</div>

###### Encoding

<div>

    LDRSW  <Xt>, [<Xn|SP>{, #<pimm>}]

</div>

###### Decode for this encoding

<div>

    var wback : boolean = FALSE;
    let postindex : boolean = FALSE;
    let offset : bits(64) = LSL(ZeroExtend{64}(imm12), 2);

</div>

For information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>, and particularly <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-17-CONSTRAINED-UNPREDICTABLE-behavior-for-A64-instructions?lang=en#chdcbfdd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-17-CONSTRAINED-UNPREDICTABLE-behavior-for-A64-instructions?lang=en#chdcbfdd">LDRSW (immediate)</a>.

###### Assembler Symbols

\<Xt\>  
<a href="" id="isa_ldrsw_imm_xtorxzr__11">​</a>

Is the 64-bit name of the general-purpose register to be transferred, encoded in the “Rt” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_ldrsw_imm_xnsp_option">​</a>

Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the “Rn” field.

<!-- -->

\<simm\>  
<a href="" id="isa_ldrsw_imm_simm__3">​</a>

Is the signed immediate byte offset, in the range -256 to 255, encoded in the “imm9” field.

<!-- -->

\<pimm\>  
<a href="" id="isa_ldrsw_imm_pimm__6">​</a>

Is the optional positive immediate byte offset, a multiple of 4 in the range 0 to 16380, defaulting to 0 and encoded in the “imm12” field as \<pimm\>/4.

###### Shared Decode

<div>

    let t : integer{} = UInt(Rt);
    let n : integer{} = UInt(Rn);
    let nontemporal : boolean = FALSE;
    let tagchecked : boolean = wback || n != 31;
    var c : Constraint;
    var wb_unknown : boolean = FALSE;
    if wback && n == t && n != 31 then
        c = ConstrainUnpredictable(Unpredictable_WBOVERLAPLD);
        assert c IN {Constraint_WBSUPPRESS, Constraint_UNKNOWN, Constraint_UNDEF, Constraint_NOP};
        case c of
            when Constraint_WBSUPPRESS => wback = FALSE;       // Writeback is suppressed
            when Constraint_UNKNOWN =>    wb_unknown = TRUE;   // Writeback is UNKNOWN
            when Constraint_UNDEF =>      EndOfDecode(Decode_UNDEF);
            when Constraint_NOP =>        EndOfDecode(Decode_NOP);
        end;
    end;

</div>

###### Operation

<div>

    var address : bits(64);
    let privileged : boolean = PSTATE.EL != EL0;
    let accdesc : AccessDescriptor = CreateAccDescGPR(MemOp_LOAD, nontemporal, privileged,
                                                      tagchecked, t);
    if n == 31 then
        CheckSPAlignment();
        address = SP{64}();
    else
        address = X{64}(n);
    end;
    if !postindex then
        address = AddressAdd(address, offset, accdesc);
    end;
    let data : bits(32) = Mem{32}(address, accdesc);
    X{64}(t) = SignExtend{64}(data);
    if wback then
        if wb_unknown then
            address = ARBITRARY : bits(64);
        elsif postindex then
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
