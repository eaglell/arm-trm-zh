##### ​J1.2.107 SPESampleMemSet

##### J1.2.107 SPESampleMemSet

<div>

    // SPESampleMemSet()
    // =================
    // Callback used by memory set instructions to pass data back to the SPU.
    func SPESampleMemSet()
    begin
        SPESampleOpAttr.op_type   = SPEOpType_Store;
        SPESampleOpAttr.ldst_type = SPELDSTType_MemSet;
    end;

</div>
