##### ​J1.2.230 DecodeRegExtend

##### J1.2.230 DecodeRegExtend

<div>

    // DecodeRegExtend()
    // =================
    // Decode a register extension option
    func DecodeRegExtend(op : bits(3)) => ExtendType
    begin
        case op of
            when ‘000’ => return ExtendType_UXTB;
            when ‘001’ => return ExtendType_UXTH;
            when ‘010’ => return ExtendType_UXTW;
            when ‘011’ => return ExtendType_UXTX;
            when ‘100’ => return ExtendType_SXTB;
            when ‘101’ => return ExtendType_SXTH;
            when ‘110’ => return ExtendType_SXTW;
            when ‘111’ => return ExtendType_SXTX;
        end;
    end;

</div>
