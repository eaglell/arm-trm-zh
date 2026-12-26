##### ​C9.2.271 STR
(table)

##### C9.2.271 STR (table)

Store ZT0 register

This instruction stores the 64-byte ZT0 register to the memory address provided in the 64-bit scalar base register. This instruction is unpredicated.

The store is performed as contiguous byte accesses, with no endian conversion and no guarantee of single-copy atomicity larger than a byte. However, if alignment is checked, then the base register must be aligned to 16 bytes.

This instruction does not require the PE to be in Streaming SVE mode, and it is expected that this instruction will not experience a significant slowdown due to contention with other PEs that are executing in Streaming SVE mode.

###### SME2

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a7d9?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a7d9" />

</div>

###### Encoding

<div>

    STR  ZT0, [<Xn|SP>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
    let n : integer = UInt(Rn);
    let esize : integer{} = 8;

</div>

###### Assembler Symbols

\<Xn\|SP\>  
<a href="" id="isa_str_zt_br_xnsp__3">​</a>

Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the “Rn” field.

###### Operation

<div>

    CheckSMEEnabled();
    CheckSMEZT0Enabled();
    let tablesize : integer{} = 512;
    let elements : integer{} = tablesize DIV esize;
    var addr : bits(64);
    let table : bits(tablesize) = ZT0{tablesize}();
    let contiguous : boolean = TRUE;
    let nontemporal : boolean = FALSE;
    let tagchecked : boolean = n != 31;
    let accdesc : AccessDescriptor = CreateAccDescSME(MemOp_STORE, nontemporal, contiguous,
                                                      tagchecked);
    if n == 31 then
        CheckSPAlignment();
        addr = SP{64}();
    else
        addr = X{64}(n);
    end;
    let aligned : boolean = IsAlignedSize(addr, 16);
    if !aligned && AlignmentEnforced() then
        let fault : FaultRecord = AlignmentFault(accdesc, addr);
        AArch64_Abort(fault);
    end;
    for e = 0 to elements-1 do
        AArch64_MemSingle{esize}(addr, accdesc, aligned) = GetElem{esize, tablesize}(table, e);
        addr = AddressIncrement(addr, esize DIV 8, accdesc);
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
