##### ​J1.4.438 CreateAccDescSME

##### J1.4.438 CreateAccDescSME

<div>

    // CreateAccDescSME()
    // ==================
    // Access descriptor for SME loads/stores
    func CreateAccDescSME(memop : MemOp, nontemporal : boolean, contiguous : boolean,
                          tagchecked : boolean) => AccessDescriptor
    begin
        var accdesc : AccessDescriptor = NewAccDesc(AccessType_SME);
        accdesc.nontemporal     = nontemporal;
        accdesc.read            = memop == MemOp_LOAD;
        accdesc.write           = memop == MemOp_STORE;
        accdesc.pan             = TRUE;
        accdesc.contiguous      = contiguous;
        accdesc.streamingsve    = TRUE;
        if ImpDefBool(“No tag checking of SME LDR & STR instructions”) then
            accdesc.tagchecked  = FALSE;
        else
            accdesc.tagchecked  = tagchecked;
        end;
        return accdesc;
    end;

</div>
