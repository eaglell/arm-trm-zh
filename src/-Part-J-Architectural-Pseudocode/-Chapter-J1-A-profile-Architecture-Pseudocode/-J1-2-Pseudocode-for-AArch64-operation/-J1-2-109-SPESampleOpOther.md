##### ​J1.2.109 SPESampleOpOther

##### J1.2.109 SPESampleOpOther

<div>

    // SPESampleOpOther()
    // ==================
    // Add other operation to sample storage.
    func SPESampleOpOther(conditional : boolean, cond_pass : boolean,
                          is_fp : boolean, is_simd : boolean)
    begin
        SPESampleOpAttr.is_simd = is_simd;
        SPESampleOpOther(conditional, cond_pass, is_fp);
    end;
    func SPESampleOpOther(conditional : boolean, cond_pass : boolean, is_fp : boolean)
    begin
        SPESampleOpAttr.cond_pass = cond_pass;
        SPESampleOpAttr.is_floating_point = is_fp;
        SPESampleOpOther(conditional);
    end;
    func SPESampleOpOther(conditional : boolean)
    begin
        SPESampleOpAttr.is_conditional = conditional;
        SPESampleOpAttr.op_type = SPEOpType_Other;
    end;

</div>
