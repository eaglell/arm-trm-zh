##### ​J1.2.93 SPEOpAttr

##### J1.2.93 SPEOpAttr

<div>

    // SPEOpAttr
    // =========
    // Attributes of sampled operation filtered by SPECollectRecord().
    type SPEOpAttr of record {
        op_type : SPEOpType,
        ldst_type : SPELDSTType,
        branch_is_direct : boolean,
        branch_has_link : boolean,
        procedure_return : boolean,
        is_conditional : boolean,
        is_floating_point : boolean,
        is_simd : boolean,
        cond_pass : boolean,
        at : boolean,
        is_acquire_release : boolean,
        is_predicated : boolean,
        evl : bits(3),
        is_gather_scatter : boolean,
        is_exclusive : boolean,
        ets : bits(4),
        addr_valid : boolean
    };

</div>
