##### ​J1.2.102
SPESampleExtendedLoadStore

##### J1.2.102 SPESampleExtendedLoadStore

<div>

    // SPESampleExtendedLoadStore()
    // ============================
    // Sets the subclass of the operation type packet for
    // extended load/store operations.
    func SPESampleExtendedLoadStore(ar : boolean, excl : boolean, at : boolean, is_load : boolean)
    begin
        SPESampleOpAttr.is_acquire_release = ar;
        SPESampleOpAttr.is_exclusive       = excl;
        SPESampleOpAttr.ldst_type          = SPELDSTType_Extended;
        SPESampleOpAttr.at                 = at;
        if is_load then
            if at then
                SPESampleOpAttr.op_type = SPEOpType_LoadAtomic;
            else
                SPESampleOpAttr.op_type = SPEOpType_Load;
            end;
        else
            SPESampleOpAttr.op_type = SPEOpType_Store;
        end;
    end;

</div>
