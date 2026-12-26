##### ​J1.4.510 ExecutionCntxt

##### J1.4.510 ExecutionCntxt

<div>

    // ExecutionCntxt
    // ==============
    // Context information for prediction restriction operation.
    type ExecutionCntxt of record {
        is_vmid_valid     : boolean,        // is vmid valid for current context
        all_vmid          : boolean,        // should the operation be applied for all vmids
        vmid              : bits(MAX_VMIDBITS),
                                            // if all_vmid = FALSE, vmid to which operation is applied
        is_asid_valid     : boolean,        // is asid valid for current context
        all_asid          : boolean,        // should the operation be applied for all asids
        asid              : bits(MAX_ASIDBITS),
                                            // if all_asid = FALSE, ASID to which operation is applied
        software_context  : bits(64),       // SCXTNUM_ELx
        target_el         : bits(2),        // target EL at which operation is performed
        security          : SecurityState,
        restriction       : RestrictType    // type of restriction operation
    };

</div>
