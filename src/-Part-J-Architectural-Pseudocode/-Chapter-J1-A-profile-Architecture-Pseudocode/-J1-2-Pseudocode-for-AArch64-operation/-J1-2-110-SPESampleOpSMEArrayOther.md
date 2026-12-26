##### ​J1.2.110 SPESampleOpSMEArrayOther

##### J1.2.110 SPESampleOpSMEArrayOther

<div>

    // SPESampleOpSMEArrayOther()
    // ==========================
    // Sets the subclass of the operation type packet to Other, SME array.
    func SPESampleOpSMEArrayOther(floating_point : boolean, size : integer)
    begin
        // If the sampled effective vector or tile size is not a power of two, or is less than 128 bits,
        // the value is rounded up before it is encoded in the ets field.
        SPESampleOpAttr.is_floating_point = floating_point;
        SPESampleOpAttr.ets               = SPEEncodeETS(size);
        SPESampleOpAttr.op_type           = SPEOpType_OtherSME;
        SPESampleOpAttr.is_simd           = TRUE;
    end;

</div>
