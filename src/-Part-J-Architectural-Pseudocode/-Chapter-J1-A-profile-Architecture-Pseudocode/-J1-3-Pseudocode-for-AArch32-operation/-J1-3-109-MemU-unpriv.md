##### ​J1.3.109 MemU_unpriv

##### J1.3.109 MemU_unpriv

<div>

    // MemU_unpriv
    // ===========
    accessor MemU_unpriv{size : integer{8, 16, 32, 64}}(address : bits(32)) <=> value : bits(size)
    begin
        getter
            let nontemporal : boolean = FALSE;
            let privileged : boolean  = FALSE;
            let tagchecked : boolean  = FALSE;
            let accdesc : AccessDescriptor = CreateAccDescGPR(MemOp_LOAD, nontemporal, privileged,
                                                                tagchecked);
            return Mem_with_type{size}(address, accdesc);
        end;
        setter
            let nontemporal : boolean = FALSE;
            let privileged : boolean  = FALSE;
            let tagchecked : boolean  = FALSE;
            let accdesc : AccessDescriptor = CreateAccDescGPR(MemOp_STORE, nontemporal, privileged,
                                                              tagchecked);
            Mem_with_type{size}(address, accdesc) = value;
        end;
    end;

</div>
