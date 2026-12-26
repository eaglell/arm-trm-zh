##### ​J1.2.103 SPESampleGCSSS2

##### J1.2.103 SPESampleGCSSS2

<div>

    // SPESampleGCSSS2()
    // =================
    // Sets the subclass of the operation type packet for GCSSS2 load/store operations.
    func SPESampleGCSSS2()
    begin
        // GCSSS2 does a read and a write.
        let record_load : boolean = SPEMultiAccessSample();
        SPESampleOpAttr.op_type   = if record_load then SPEOpType_Load else SPEOpType_Store;
        SPESampleOpAttr.ldst_type = SPELDSTType_GCSSS2;
    end;

</div>
