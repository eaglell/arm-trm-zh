##### ​J1.2.111 SPESampleOpSVEOther

##### J1.2.111 SPESampleOpSVEOther

<div>

    // SPESampleOpSVEOther()
    // =====================
    // Callback used by SVE, Other operations to pass data back to the SPU.
    func SPESampleOpSVEOther(vl : integer, predicated : boolean, floating_point : boolean)
    begin
        SPESampleOpAttr.is_predicated     = predicated;
        SPESampleOpAttr.is_floating_point = floating_point;
        SPESampleOpAttr.evl               = SPEEncodeEVL(vl);
        SPESampleOpAttr.op_type           = SPEOpType_OtherSVE;
    end;

</div>
