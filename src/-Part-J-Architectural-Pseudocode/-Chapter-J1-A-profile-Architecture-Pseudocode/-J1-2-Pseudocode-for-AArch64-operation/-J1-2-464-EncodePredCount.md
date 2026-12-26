##### ​J1.2.464 EncodePredCount

##### J1.2.464 EncodePredCount

<div>

    // EncodePredCount()
    // =================
    func EncodePredCount{width}(esize : ESize, elements : integer,
                                count_in : integer, invert_in : boolean) => bits(width)
    begin
        var count : integer  = count_in;
        var invert : boolean = invert_in;
        let PL : PredLen = CurrentVL() DIV 8;
        assert width == PL;
        assert count >=0 && count <= elements;
        var pred : bits(16);
        if count == 0 then
            return Zeros{width};
        end;
        if invert then
            count = elements - count;
        elsif count == elements then
            count = 0;
            invert = TRUE;
        end;
        let inv : bit = (if invert then ‘1’ else ‘0’);
        case esize of
            when 8  => pred = inv :: count[13:0] ::    ‘1’;
            when 16 => pred = inv :: count[12:0] ::   ‘10’;
            when 32 => pred = inv :: count[11:0] ::  ‘100’;
            when 64 => pred = inv :: count[10:0] :: ‘1000’;
        end;
        return ZeroExtend{width}(pred);
    end;

</div>
