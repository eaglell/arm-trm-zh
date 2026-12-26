##### ​J1.2.106 SPESampleMemCopy

##### J1.2.106 SPESampleMemCopy

<div>

    // SPESampleMemCopy()
    // ==================
    // Sets the subclass of the operation type packet for Memory Copy load/store
    // operations.
    func SPESampleMemCopy()
    begin
        // MemCopy does a read and a write.
        let record_load : boolean = SPEMultiAccessSample();
        SPESampleOpAttr.op_type   = if record_load then SPEOpType_Load else SPEOpType_Store;
        SPESampleOpAttr.ldst_type = SPELDSTType_MemCopy;
    end;

</div>
