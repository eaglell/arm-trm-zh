##### ​J1.2.112
SPESampleOpSVESMELoadStore

##### J1.2.112 SPESampleOpSVESMELoadStore

<div>

    // SPESampleOpSVESMELoadStore()
    // ============================
    // Callback used by SVE or SME loads and stores to pass data to SPE.
    func SPESampleOpSVESMELoadStore(is_gather_scatter : boolean, vl : integer, predicated : boolean,
                                    is_load : boolean)
    begin
        SPESampleOpAttr.is_gather_scatter = is_gather_scatter;
        SPESampleOpAttr.is_predicated     = predicated;
        SPESampleOpAttr.evl               = SPEEncodeEVL(vl);
        assert SPESampleOpAttr.evl != ‘111’;
        SPESampleOpAttr.op_type = if is_load then SPEOpType_Load else SPEOpType_Store;
        SPESampleOpAttr.ldst_type = SPELDSTType_SVESME;
    end;

</div>
