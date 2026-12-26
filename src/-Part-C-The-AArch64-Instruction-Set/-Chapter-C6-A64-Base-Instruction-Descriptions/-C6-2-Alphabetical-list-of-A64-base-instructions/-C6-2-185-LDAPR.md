##### ​C6.2.185 LDAPR

##### C6.2.185 LDAPR

Load-acquire RCpc register

This instruction derives an address from a base register value, loads a 32-bit word or 64-bit doubleword from the derived address in memory, and writes it to a register.

`LDAPR` loads from memory with AcquirePC semantics.

For more information about memory ordering semantics, see <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-10-Load-Acquire--Load-AcquirePC--and-Store-Release?lang=en#beihchef" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-10-Load-Acquire--Load-AcquirePC--and-Store-Release?lang=en#beihchef">Load-Acquire, Load-AcquirePC, and Store-Release</a>.

For information about addressing modes, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb">Load/Store addressing modes</a>.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-185-LDAPR?lang=en#isa_ldapr_iclass_post_index" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-185-LDAPR?lang=en#isa_ldapr_iclass_post_index">Post-index</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-185-LDAPR?lang=en#isa_ldapr_iclass_no_offset" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-185-LDAPR?lang=en#isa_ldapr_iclass_no_offset">No offset</a>

###### Post-index

###### (FEAT_LRCPC3)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa18?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa18" />

</div>

###### Encoding for the 32-bit variant

Applies when `(size == '10')`

<div>

    LDAPR  <Wt>, [<Xn|SP>], #4

</div>

###### Encoding for the 64-bit variant

Applies when `(size == '11')`

<div>

    LDAPR  <Xt>, [<Xn|SP>], #8

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_LRCPC3) then EndOfDecode(Decode_UNDEF); end;
    let t : integer{} = UInt(Rt);
    let n : integer{} = UInt(Rn);
    var wback : boolean = TRUE;
    let acquirepc : boolean = TRUE;
    let regsize : integer{} = if size == ‘11’ then 64 else 32;
    let datasize : integer{} = 8 << UInt(size);
    let offset : integer = 1 << UInt(size);
    let tagchecked : boolean = TRUE;
    var wb_unknown : boolean = FALSE;
    if n == t && n != 31 then
        let c : Constraint = ConstrainUnpredictable(Unpredictable_WBOVERLAPLD);
        assert c IN {Constraint_WBSUPPRESS, Constraint_UNKNOWN, Constraint_UNDEF, Constraint_NOP};
        case c of
            when Constraint_WBSUPPRESS => wback = FALSE;        // writeback is suppressed
            when Constraint_UNKNOWN =>    wb_unknown = TRUE;    // writeback is UNKNOWN
            when Constraint_UNDEF =>      EndOfDecode(Decode_UNDEF);
            when Constraint_NOP =>        EndOfDecode(Decode_NOP);
        end;
    end;

</div>

###### No offset

###### (FEAT_LRCPC)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89a4c?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89a4c" />

</div>

###### Encoding for the 32-bit variant

Applies when `(size == '10')`

<div>

    LDAPR  <Wt>, [<Xn|SP> {, #0}]

</div>

###### Encoding for the 64-bit variant

Applies when `(size == '11')`

<div>

    LDAPR  <Xt>, [<Xn|SP> {, #0}]

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_LRCPC) then EndOfDecode(Decode_UNDEF); end;
    let t : integer{} = UInt(Rt);
    let n : integer{} = UInt(Rn);
    let wback : boolean = FALSE;
    let acquirepc : boolean = TRUE;
    let regsize : integer{} = if size == ‘11’ then 64 else 32;
    let datasize : integer{} = 8 << UInt(size);
    let offset : integer = 0;
    let tagchecked : boolean = n != 31;
    let wb_unknown : boolean = FALSE;

</div>

###### Assembler Symbols

\<Wt\>  
<a href="" id="isa_ldapr_wtorwzr__2">​</a>

Is the 32-bit name of the general-purpose register to be loaded, encoded in the “Rt” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_ldapr_xnsp_option">​</a>

Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the “Rn” field.

<!-- -->

\<Xt\>  
<a href="" id="isa_ldapr_xtorxzr__8">​</a>

Is the 64-bit name of the general-purpose register to be loaded, encoded in the “Rt” field.

###### Operation

<div>

    var address : bits(64);
    var data : bits(datasize);
    let accdesc : AccessDescriptor = CreateAccDescLDAcqPC(tagchecked, acquirepc, t);
    if n == 31 then
        CheckSPAlignment();
        address = SP{64}();
    else
        address = X{64}(n);
    end;
    data = Mem{datasize}(address, accdesc);
    X{regsize}(t) = ZeroExtend{regsize}(data);
    if wback then
        if wb_unknown then
            address = ARBITRARY : bits(64);
        else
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
