##### ​J1.2.104
SPESampleGeneralPurposeLoadStore

##### J1.2.104 SPESampleGeneralPurposeLoadStore

<div>

    // SPESampleGeneralPurposeLoadStore()
    // ==================================
    // Sets the subclass of the operation type packet for general
    // purpose load/store operations.
    func SPESampleGeneralPurposeLoadStore(is_load : boolean)
    begin
        SPESampleOpAttr.ldst_type = SPELDSTType_General;
        SPESampleOpAttr.op_type = if is_load then SPEOpType_Load else SPEOpType_Store;
    end;

</div>
